#!/usr/bin/env python3
"""Check a study-drills bank before the learner sees it.

    python3 validate_bank.py path/to/bank.json
    python3 validate_bank.py path/to/bank.json --draft       # before (re)building: skip the page checks
    python3 validate_bank.py path/to/bank.json --browser     # also load the page headlessly
    python3 validate_bank.py path/to/bank.json --check-links # also fetch every anchor URL
    python3 validate_bank.py path/to/bank.json --no-anchors  # source has no addressable locations

Exit status is 1 if there is any FAIL, else 0. WARN lines never fail the run:
read each one and either fix it or decide it does not apply.

Checked: schema per problem type, unique and well-formed ids, anchors, hints
on long-form problems, text the page would render wrongly (lost LaTeX
backslashes, unbalanced $, unsupported Markdown), exercise files matching
their starter code, and (when the built page exists next to the bank) that
the page is in sync with the bank and the template was not edited by hand.

--browser loads the page in headless Chrome/Chromium three times: as the
learner first sees it, with every hint revealed, and with every answer,
explanation, rubric and model answer revealed, so math is checked everywhere.
--check-links fetches each anchor URL once and checks that it loads and that
its #fragment is an id on that page (needs network; skipped if offline).
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from html import unescape

TYPES = ("choice", "short", "numeric", "order", "match", "code", "open")
LONG_PROMPT = 400  # characters; longer prompts count as long-form and need hints
BANK_RE = re.compile(r'(<script type="application/json" id="bank">)(.*?)(</script>)', re.S)

fails = []
warns = []


def fail(where, msg):
    fails.append("%s: %s" % (where, msg))


def warn(where, msg):
    warns.append("%s: %s" % (where, msg))


def is_str(x):
    return isinstance(x, str) and x.strip() != ""


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def norm(s):
    """Same normalisation the page applies to short answers."""
    s = re.sub(r"[`'\"]", "", str(s).lower())
    s = re.sub(r"\s+", " ", s)
    return re.sub(r"[.\s]+$", "", s).strip()


# ---------------------------------------------------------------- text checks

def strip_code(text):
    """Remove fenced and inline code so Markdown/math checks ignore it."""
    text = re.sub(r"```[^\n]*\n.*?```", " ", text, flags=re.S)
    return re.sub(r"`[^`\n]+`", " ", text)


def check_text(where, text, code=False):
    """Checks on one string. code=True for raw code fields (shown verbatim)."""
    if not isinstance(text, str):
        return
    for ch, cmd in (("\x08", "\\b… (\\beta, \\binom, \\bar)"), ("\x0c", "\\f… (\\frac, \\forall)"),
                    ("\r", "\\r… (\\rightarrow, \\rho)")):
        if ch in text:
            fail(where, "contains a control character where a LaTeX command probably was: %s. "
                        "In JSON every LaTeX backslash must be doubled (\"\\\\frac\")." % cmd)
    if code:
        return
    prose = strip_code(text)
    if "\t" in prose:
        fail(where, "contains a tab outside code, probably a lost LaTeX backslash (\\to, \\times, "
                    "\\text, \\theta). Double the backslash in JSON.")
    lines = prose.split("\n")
    odd = [len(re.findall(r"\$", ln.replace("$$", ""))) % 2 == 1 for ln in lines]
    nl_tail = re.compile(r"(eq|e|u|abla|ot|otin|i|eg|mid|leq|geq|subseteq|supseteq|exists|parallel|ewline)\b")
    for i, ln in enumerate(lines):
        if not odd[i]:
            continue
        if i + 1 < len(lines) and nl_tail.match(lines[i + 1]):
            fail(where, "a line break sits inside math before %r: \"\\n…\" in JSON ate a LaTeX command "
                        "(\\neq, \\nu, \\nabla, \\not…). Double the backslash." % lines[i + 1].strip()[:20])
        elif i + 1 < len(lines) and odd[i + 1]:
            fail(where, "a $…$ span is split by a line break near %r. Usually \"\\n…\" in JSON ate a "
                        "LaTeX command (\\neq, \\nu, \\nabla, \\not): double the backslash." % ln.strip()[-40:])
        elif i > 0 and odd[i - 1]:
            pass  # second half of the split span reported above
        else:
            warn(where, "odd number of $ on a line (%r). Every $ starts math on the page; for money write "
                        "\"USD 5\" or \"5 dollars\"." % ln.strip()[:50])
    for m in re.finditer(r"(?<!\$)\$([^$\n]+)\$(?!\$)", prose):
        if re.match(r"^\d[\d,.]*\s+[A-Za-z]{2,}", m.group(1)):
            warn(where, "\"$%s$\" looks like two prices, not math; it will render as math. "
                        "Write \"USD\" or \"dollars\"." % m.group(1)[:40])
    if re.search(r"(?m)^\s{0,3}#{1,6}\s+\S", prose):
        warn(where, "Markdown headings (#) are not rendered by the page; use **bold** or a plain sentence.")
    if re.search(r"(?m)^\s*\d+[.)]\s+\S.*\n\s*\d+[.)]\s+\S", prose):
        warn(where, "numbered lists are not rendered as lists (lines are joined with line breaks); "
                    "that is readable, but use \"- \" items if you want a real list.")
    if re.search(r"(?m)^\s*\|.*\|\s*$", prose) and re.search(r"\|\s*:?-{2,}", prose):
        warn(where, "Markdown tables are not rendered; use a list or a code block.")
    if re.search(r"!\[[^\]]*\]\(", prose):
        warn(where, "images are not rendered; describe the figure in words or drop the problem.")
    if re.search(r"</?(br|b|i|em|strong|sub|sup|span|div|p|ul|ol|li|table|img)\b[^>]*>", prose, re.I):
        warn(where, "HTML tags are shown literally, not rendered; use Markdown-lite or $math$.")
    for m in re.finditer(r"\[[^\]]+\]\((\S*)", prose):
        url = m.group(1)
        if not re.match(r"https?:", url):
            warn(where, "link target %r is not http(s); the page only links http(s) URLs." % url[:50])
        elif "(" in url:
            warn(where, "link URL contains parentheses (%r); the page cuts it at the first \")\". "
                        "Percent-encode them as %%28 and %%29." % url[:60])
    for i, ln in enumerate(lines[1:], 1):
        if re.match(r"\s*- ", ln) and lines[i - 1].strip() and not re.match(r"\s*- ", lines[i - 1]):
            warn(where, "a \"- \" list directly follows a text line; put a blank line before the list "
                        "or it renders as plain lines.")
            break


def check_plain(where, text):
    """Titles and labels are shown as plain text (and reused in menus and pasted requests)."""
    if isinstance(text, str) and re.search(r"\$|`|\*\*", text):
        warn(where, "%r: titles and labels are plain text. Math, backticks and bold do not render in the "
                    "unit menu or in the request the learner pastes; say it in words." % text[:50])


def check_anchor(where, a, need_url, required):
    if a is None:
        if required:
            fail(where, "missing anchor: every problem points at the passage it tests "
                        "({label, url}). Use --no-anchors only if the source has no pages, headings, "
                        "timestamps or slides at all.")
        return
    if not isinstance(a, dict) or not is_str(a.get("label")):
        fail(where, "anchor needs a non-empty label")
        return
    check_plain(where + " anchor label", a["label"])
    url = a.get("url")
    if url is not None and not is_str(url):
        fail(where, "anchor.url must be a non-empty string when present")
    elif need_url and not url:
        fail(where, "anchor has no url although the source is online; link the heading "
                    "(with its #fragment) or the page")


# ------------------------------------------------------------ problem checks

def check_problem(p, unit, ctx):
    pid = p.get("id") if isinstance(p, dict) else None
    where = pid if is_str(pid) else "%s problem #%d" % (unit.get("id"), ctx["index"])
    if not isinstance(p, dict):
        fail(where, "problem must be an object")
        return
    if not is_str(pid):
        fail(where, "missing id")
    else:
        if pid in ctx["ids"]:
            fail(where, "duplicate id")
        ctx["ids"].add(pid)
        if not re.match(r"^%s-p\d+$" % re.escape(str(unit.get("id"))), pid):
            fail(where, "id should be \"<unit id>-p<number>\" (e.g. %s-p1) so new problems can continue "
                        "the numbering" % unit.get("id"))
    t = p.get("type")
    if t not in TYPES:
        fail(where, "type %r is not one of %s" % (t, ", ".join(TYPES)))
        return
    if not is_str(p.get("prompt")):
        fail(where, "missing prompt")
    if p.get("from") not in ("source", "generated"):
        fail(where, 'from must be "source" or "generated"')
    check_anchor(where, p.get("anchor"), ctx["need_url"], ctx["anchors"])

    for key in ("prompt", "explanation"):
        check_text("%s.%s" % (where, key), p.get(key))
    if "code" in p:
        if not is_str(p["code"]):
            fail(where, "code must be a non-empty string when present")
        check_text(where + ".code", p["code"], code=True)

    hints = p.get("hints")
    if hints is not None:
        if not isinstance(hints, list) or not all(is_str(h) for h in hints):
            fail(where, "hints must be a list of non-empty strings")
            hints = None
        else:
            for i, h in enumerate(hints):
                check_text("%s.hints[%d]" % (where, i), h)
    nh = len(hints or [])
    long_prompt = len(str(p.get("prompt") or "")) > LONG_PROMPT
    if t in ("code", "open") or long_prompt:
        if not 2 <= nh <= 3:
            why = "a %s problem" % t if t in ("code", "open") else "a prompt over %d characters" % LONG_PROMPT
            fail(where, "long-form problems need 2–3 stepped hints (this is %s; it has %d)" % (why, nh))
    elif nh > 3:
        fail(where, "at most 3 hints (has %d)" % nh)

    if t != "open" and not is_str(p.get("explanation")):
        fail(where, "missing explanation: the learner needs to know why the answer is the answer")

    if t == "choice":
        opts = p.get("options")
        if not isinstance(opts, list) or len(opts) < 2:
            fail(where, "choice needs an options list with at least 2 options")
            return
        texts = []
        for i, o in enumerate(opts):
            ow = "%s option %s" % (where, chr(65 + i))
            if not isinstance(o, dict) or not is_str(o.get("text")):
                fail(ow, "needs text")
                continue
            texts.append(norm(o["text"]))
            if not is_str(o.get("why")):
                fail(ow, "needs a why (one line on why it is right or wrong)")
            if "correct" in o and not isinstance(o["correct"], bool):
                fail(ow, "correct must be true or false")
            check_text(ow + ".text", o.get("text"))
            check_text(ow + ".why", o.get("why"))
            if re.search(r"\b(all|none) of the above\b|\bboth [a-d] and [a-d]\b", o["text"], re.I):
                warn(ow, "\"all/none of the above\" tests test-taking, not the idea; ask a multi-select "
                         "(multi: true) or write a real option.")
        correct = [i for i, o in enumerate(opts) if isinstance(o, dict) and o.get("correct") is True]
        if not correct:
            fail(where, "no option is marked correct")
        if len(correct) == len(opts):
            warn(where, "every option is correct")
        if len(set(texts)) != len(texts):
            fail(where, "two options have the same text")
        if len(correct) == 1 and len(opts) >= 3:
            ctx["positions"].append(correct[0])
            lens = [len(o.get("text", "")) for o in opts if isinstance(o, dict)]
            right = lens[correct[0]]
            rest = [n for i, n in enumerate(lens) if i != correct[0]]
            if right > 60 and right > 1.6 * max(rest):
                warn(where, "the correct option is much longer than the others, which gives it away; "
                            "even out the lengths.")
    elif t == "short":
        acc = p.get("accept")
        if not isinstance(acc, list) or not acc or not all(is_str(a) for a in acc):
            fail(where, "short needs accept: a non-empty list of accepted answers")
        else:
            if any(len(a) > 40 for a in acc):
                warn(where, "an accepted answer is over 40 characters; exact matching will reject "
                            "correct answers worded differently. Ask for a word or two, or use open.")
            if len(set(norm(a) for a in acc)) != len(acc):
                warn(where, "accept has entries that are identical after normalisation (case, spacing, "
                            "backticks, quotes and a final period are ignored already)")
    elif t == "numeric":
        n = p.get("numeric")
        if not isinstance(n, dict) or not is_num(n.get("value")) or not is_num(n.get("tol")):
            fail(where, "numeric needs numeric: {value, tol} with number values (tol 0 for exact)")
        else:
            v, tol = n["value"], n["tol"]
            if tol < 0:
                fail(where, "numeric.tol must not be negative")
            if "unit" in n and not is_str(n["unit"]):
                fail(where, "numeric.unit must be a non-empty string when present")
            if tol == 0 and float(v) != int(v):
                warn(where, "non-integer value with tol 0: a correctly rounded answer will be marked "
                            "wrong. Give a tolerance.")
            if v != 0 and (abs(v) >= 1e6 or abs(v) < 1e-3):
                warn(where, "very large or small value (%g): the page reads the first number typed, so "
                            "\"2.5 x 10^3\" is read as 2.5 (only 2.5e3 works). Rescale the unit so the "
                            "answer is an ordinary number, or tell the learner to use e-notation." % v)
            if tol and v and abs(tol) >= abs(v):
                warn(where, "tol is as large as the value itself; almost any answer passes")
    elif t == "order":
        items = p.get("items")
        if not isinstance(items, list) or len(items) < 3 or not all(is_str(i) for i in items):
            fail(where, "order needs items: at least 3 non-empty strings, in the correct order")
        else:
            if len(set(norm(i) for i in items)) != len(items):
                fail(where, "order has duplicate items")
            if len(items) > 7:
                warn(where, "%d items to order: past 7 it becomes a chore of moving rows; split it or "
                            "drop the less important steps" % len(items))
            for i, it in enumerate(items):
                check_text("%s.items[%d]" % (where, i), it)
    elif t == "match":
        pairs = p.get("pairs")
        ok = isinstance(pairs, list) and len(pairs) >= 2 and all(
            isinstance(x, list) and len(x) == 2 and is_str(x[0]) and is_str(x[1]) for x in pairs)
        if not ok:
            fail(where, "match needs pairs: at least 2 [left, right] pairs of non-empty strings")
        else:
            rights = [norm(x[1]) for x in pairs]
            lefts = [norm(x[0]) for x in pairs]
            if len(set(rights)) != len(rights):
                fail(where, "match has duplicate right-hand sides, so two pairings are equally correct "
                            "but only one is accepted. For sorting into categories use one choice or "
                            "short problem per item, or make each right side unique.")
            if len(set(lefts)) != len(lefts):
                fail(where, "match has duplicate left-hand sides")
            if len(pairs) < 3:
                warn(where, "a 2-pair match is a coin flip; use at least 3 pairs or another shape")
            for i, x in enumerate(pairs):
                check_text("%s.pairs[%d] left" % (where, i), x[0])
                if re.search(r"\$|\*\*|\]\(", x[1]):
                    fail("%s.pairs[%d] right" % (where, i),
                         "right-hand sides are shown in a plain dropdown: no math, bold or links. Put "
                         "the formatted side on the left, or say it in words.")
                if len(x[1]) > 70:
                    warn("%s.pairs[%d] right" % (where, i),
                         "right-hand side over 70 characters is hard to read in a dropdown; put the "
                         "long side on the left.")
    elif t == "code":
        for key in ("lang", "file", "run", "starter", "solution"):
            if not is_str(p.get(key)):
                fail(where, "code needs %s" % key)
        for key in ("starter", "solution"):
            check_text("%s.%s" % (where, key), p.get(key), code=True)
        if is_str(p.get("starter")) and p.get("starter") == p.get("solution"):
            fail(where, "starter and solution are identical")
        if is_str(p.get("file")) and is_str(p.get("starter")) and ctx["files"]:
            path = os.path.join(ctx["dir"], p["file"])
            if not os.path.isfile(path):
                fail(where, "exercise file not found: %s (paths are relative to the bank's folder)" % p["file"])
            else:
                with open(path, encoding="utf-8", errors="replace") as f:
                    body = f.read()
                if squash(p["starter"]) not in squash(body):
                    warn(where, "%s does not contain this problem's starter code verbatim. Expected once the "
                                "learner has worked in the file; if you have just written it, make it match "
                                "the starter (check_exercises.py fails on this)." % p["file"])
    elif t == "open":
        rub = p.get("rubric")
        if not isinstance(rub, list) or not 2 <= len(rub) <= 5 or not all(is_str(r) for r in rub):
            fail(where, "open needs rubric: 2–5 non-empty strings, each one checkable point")
        else:
            for i, r in enumerate(rub):
                check_text("%s.rubric[%d]" % (where, i), r)
        if not is_str(p.get("solution")):
            fail(where, "open needs solution (the model answer)")
        check_text(where + ".solution", p.get("solution"))


def squash(s):
    """Compare code ignoring line endings and trailing whitespace."""
    return "\n".join(ln.rstrip() for ln in s.replace("\r\n", "\n").strip().split("\n"))


# --------------------------------------------------------------- bank checks

def check_bank(bank, bank_dir, anchors=True, files=True):
    if not isinstance(bank, dict):
        fail("bank", "top level must be an object")
        return 0
    if not is_str(bank.get("title")):
        fail("bank", "missing title (it is also the localStorage key: keep it stable once the file exists)")
    if not is_str(bank.get("file")) or not str(bank.get("file")).endswith(".html"):
        fail("bank", 'missing file: the page\'s path as the learner will name it, e.g. "ownership-drills/quiz.html"')
    src = bank.get("source")
    if not isinstance(src, dict) or not is_str(src.get("label")):
        fail("bank", "missing source: {label, url?}")
        src = {}
    if not is_str(bank.get("overview")):
        fail("bank", "missing overview")
    check_plain("bank title", bank.get("title"))
    check_text("bank.overview", bank.get("overview"))
    if "setup" in bank:
        if not is_str(bank["setup"]):
            fail("bank", "setup must be a non-empty string when present (omit it if nothing needs setting up)")
        check_text("bank.setup", bank["setup"])
    units = bank.get("units")
    if not isinstance(units, list) or not units:
        fail("bank", "units must be a non-empty list")
        return 0

    need_url = anchors and bool(re.match(r"https?:", str(src.get("url") or "")))
    ctx = {"ids": set(), "need_url": need_url, "anchors": anchors, "files": files,
           "dir": bank_dir, "positions": [], "index": 0}
    unit_ids = set()
    total = 0
    has_code = False
    for ui, u in enumerate(units):
        uw = u.get("id") if isinstance(u, dict) and is_str(u.get("id")) else "unit #%d" % (ui + 1)
        if not isinstance(u, dict):
            fail(uw, "unit must be an object")
            continue
        if not is_str(u.get("id")):
            fail(uw, "missing id")
        elif u["id"] in unit_ids:
            fail(uw, "duplicate unit id")
        elif not re.match(r"^[A-Za-z][\w-]*$", u["id"]):
            fail(uw, "unit id must start with a letter and use only letters, digits, - and _ "
                     "(it becomes a link target on the page)")
        unit_ids.add(u.get("id"))
        if not is_str(u.get("title")):
            fail(uw, "missing title")
        check_plain(uw + " title", u.get("title"))
        if "intro" in u:
            check_text(uw + ".intro", u["intro"])
            if isinstance(u["intro"], str) and len(u["intro"]) > 400:
                warn(uw, "intro is %d characters; it should be one or two sentences of motivation, "
                         "not a lesson" % len(u["intro"]))
        if "anchor" in u:
            check_anchor(uw, u["anchor"], need_url, False)
        probs = u.get("problems")
        if not isinstance(probs, list) or not probs:
            fail(uw, "problems must be a non-empty list")
            continue
        for pi, p in enumerate(probs):
            ctx["index"] = pi + 1
            check_problem(p, u, ctx)
        total += len(probs)
        kinds = [p.get("type") for p in probs if isinstance(p, dict)]
        has_code = has_code or "code" in kinds
        if len(probs) < 6:
            warn(uw, "%d problems; a unit normally has 6–10" % len(probs))
        if "code" not in kinds and "open" not in kinds:
            warn(uw, "no problem asks the learner to produce anything (no code or open problem). If "
                     "this topic involves writing code, a proof, a derivation, a translation or an "
                     "argument, at least one problem must require producing it.")

    pos = ctx["positions"]
    if len(pos) >= 4:
        top = max(set(pos), key=pos.count)
        if pos.count(top) / float(len(pos)) > 0.6:
            warn("bank", "the correct answer is option %s in %d of %d single-answer questions; options "
                         "are shown in bank order, so move the correct ones around"
                 % (chr(65 + top), pos.count(top), len(pos)))
    if has_code and not is_str(bank.get("setup")):
        warn("bank", "there are code problems but no setup section telling the learner how to run them")
    if isinstance(bank.get("overview"), str) and len(bank["overview"]) > 900:
        warn("bank", "overview is %d characters; keep it a brief recap of what the material covers"
             % len(bank["overview"]))
    return total


def check_built_page(bank, bank_path, template_path):
    """If the built page exists next to the bank, make sure it is current and untouched."""
    name = os.path.basename(str(bank.get("file") or "")) or "quiz.html"
    page = os.path.join(os.path.dirname(os.path.abspath(bank_path)), name)
    if not os.path.isfile(page):
        print("page: %s not built yet (run build_quiz.py)" % name)
        return None
    with open(page, encoding="utf-8") as f:
        html = f.read()
    found = BANK_RE.findall(html)
    if len(found) != 1:
        fail("page", "%s has no single bank <script> block; rebuild it with build_quiz.py" % name)
        return page
    try:
        embedded = json.loads(found[0][1])
    except ValueError as e:
        fail("page", "%s: embedded bank is not valid JSON (%s); rebuild it" % (name, e))
        return page
    if embedded != bank:
        fail("page", "%s is out of date: its embedded bank differs from %s. Run build_quiz.py again "
                     "(never edit the HTML by hand)." % (name, os.path.basename(bank_path)))
    if os.path.isfile(template_path):
        with open(template_path, encoding="utf-8") as f:
            tpl = f.read()
        if BANK_RE.sub("", html) != BANK_RE.sub("", tpl):
            fail("page", "%s differs from the template outside the bank block: it was edited by hand or "
                         "built from another template. Rebuild it with build_quiz.py." % name)
    return page


# ------------------------------------------------------------- browser check

def find_browser():
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    for path in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                 "/Applications/Chromium.app/Contents/MacOS/Chromium",
                 "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                 "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"):
        if os.path.isfile(path):
            return path
    return None


def reveal_states(bank):
    """localStorage states that make the page show every hint, and every piece of feedback."""
    hints, feedback = {}, {}
    for u in bank.get("units", []):
        for p in u.get("problems", []):
            pid, t = p["id"], p["type"]
            if p.get("hints"):
                hints[pid] = {"hints": len(p["hints"])}
            if t == "choice":
                feedback[pid] = {"sel": list(range(len(p["options"]))), "done": True, "status": "bad"}
            elif t in ("short", "numeric"):
                feedback[pid] = {"text": "x", "done": True, "status": "bad", "reveal": True}
            elif t == "order":
                feedback[pid] = {"order": list(range(len(p["items"]))), "done": True, "status": "ok"}
            elif t == "match":
                feedback[pid] = {"match": {}, "done": True, "status": "bad"}
            elif t == "code":
                feedback[pid] = {"done": True, "status": "seen", "sol": True}
            elif t == "open":
                feedback[pid] = {"done": True, "status": "seen", "ticks": []}
    return hints, feedback


def dump_dom(browser, html_path, profile):
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
           "--user-data-dir=" + profile, "--virtual-time-budget=10000", "--dump-dom",
           "file://" + os.path.abspath(html_path)]
    out = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=120).stdout
    return out.decode("utf-8", "replace").split('<script type="application/json" id="bank">')[0]


def math_problems(dom):
    """(count of rendered formulas, list of problems) in one dumped DOM."""
    found = []
    for e in re.findall(r'class="katex-error"[^>]*title="([^"]*)"', dom):
        found.append("math failed to render: %s" % unescape(e)[:160])
    for e in re.findall(r'mathcolor="#cc0000"[^>]*>\s*<mtext>([^<]{1,60})</mtext>', dom):
        found.append("unsupported LaTeX command shown in red: %s" % unescape(e))
    left = re.sub(r"<(pre|code|textarea|annotation|select)\b.*?</\1>", " ", dom, flags=re.S)
    left = re.sub(r"<[^>]+>", " ", left)
    for r in re.findall(r"\$[^$\n]{1,80}\$", left):
        found.append("math left unrendered on the page: %s" % unescape(r))
    return len(re.findall(r'class="katex"', dom)), found


def check_browser(page, bank, total):
    browser = find_browser()
    if not browser:
        print("browser: no Chrome/Chromium found, page not loaded (skipped)")
        return
    with open(page, encoding="utf-8") as f:
        html = f.read()
    hints, feedback = reveal_states(bank)
    tmp = tempfile.mkdtemp(prefix="study-drills-page-")
    marker = '<script type="application/json" id="bank">'
    passes = [("as first shown", None), ("hints revealed", hints), ("answers and feedback revealed", feedback)]
    has_math = "$" in json.dumps(bank)
    formulas = 0
    seen = set()
    try:
        for label, state in passes:
            path = page
            if state is not None:
                if not state:
                    continue
                seed = "<script>localStorage.setItem(%s, %s);</script>\n" % (
                    json.dumps("drills:" + str(bank.get("title"))),
                    json.dumps(json.dumps(state)).replace("</", "<\\/"))
                path = os.path.join(tmp, "page.html")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(html.replace(marker, seed + marker, 1))
            try:
                dom = dump_dom(browser, path, os.path.join(tmp, "profile"))
            except (OSError, subprocess.TimeoutExpired) as e:
                print("browser: could not run %s (%s), page not loaded (skipped)" % (os.path.basename(browser), e))
                return
            shown = len(re.findall(r'<section class="p" id="', dom))
            if "Loading problems" in dom or shown == 0:
                fail("browser", "the page did not render with %s (still showing \"Loading problems…\"): "
                                "a script error, most likely from malformed bank data" % label)
                return
            if shown != total:
                fail("browser", "the page shows %d problems but the bank has %d" % (shown, total))
            if has_math:
                n, found = math_problems(dom)
                if n == 0 and not found and state is None:
                    print("browser: KaTeX did not load (offline?), so math was NOT checked")
                    has_math = False
                formulas += n
                for msg in found:
                    if msg not in seen:
                        seen.add(msg)
                        fail("browser", "%s (%s)" % (msg, label))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("browser: loaded %s, %d problems rendered%s" % (
        os.path.basename(page), total,
        "; math checked in prompts, hints and feedback (%d formulas rendered)" % formulas if has_math else ""))


# -------------------------------------------------------------- link check

def anchor_urls(bank):
    """{url: [where, ...]} for the source, unit and problem anchors."""
    out = {}
    src = bank.get("source") or {}
    if src.get("url"):
        out.setdefault(src["url"], []).append("source")
    for u in bank.get("units", []):
        if isinstance(u.get("anchor"), dict) and u["anchor"].get("url"):
            out.setdefault(u["anchor"]["url"], []).append(str(u.get("id")))
        for p in u.get("problems", []):
            if isinstance(p.get("anchor"), dict) and p["anchor"].get("url"):
                out.setdefault(p["anchor"]["url"], []).append(str(p.get("id")))
    return out


def check_links(bank, bank_dir):
    urls = anchor_urls(bank)
    pages = {}
    checked = 0
    for url, where in sorted(urls.items()):
        base, _, frag = url.partition("#")
        tag = ", ".join(where[:4]) + ("…" if len(where) > 4 else "")
        if not re.match(r"https?:", base):
            local = os.path.join(bank_dir, urllib.parse.unquote(base))
            if not re.match(r"[a-z]+:", base) and not os.path.exists(local):
                fail("links", "%s: local anchor target not found: %s" % (tag, base))
            continue
        if base not in pages:
            try:
                req = urllib.request.Request(
                    urllib.parse.quote(base, safe=":/?&=%@+,;~()!*'"),
                    headers={"User-Agent": "Mozilla/5.0 (compatible; study-drills-link-check)"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    body = r.read(8000000).decode("utf-8", "replace")
                ids = set(unescape(i) for i in re.findall(r'\b(?:id|name)\s*=\s*"([^"]+)"', body))
                ids |= set(unescape(i) for i in re.findall(r"\b(?:id|name)\s*=\s*'([^']+)'", body))
                pages[base] = ids
            except urllib.error.HTTPError as e:
                pages[base] = "HTTP %d" % e.code
            except (urllib.error.URLError, OSError, ValueError) as e:
                pages[base] = None
                print("links: could not reach %s (%s); not checked" % (base, e))
        got = pages[base]
        if got is None:
            continue
        if isinstance(got, str):
            fail("links", "%s: %s returned %s" % (tag, base, got))
            continue
        checked += 1
        if frag and frag not in got and urllib.parse.unquote(frag) not in got:
            fail("links", "%s: no element with id %r on %s, so the link opens the top of the page. "
                          "Take the fragment from an id in the page itself." % (tag, urllib.parse.unquote(frag), base))
    print("links: %d anchor URLs checked on %d pages" % (checked, sum(1 for v in pages.values() if isinstance(v, set))))


# ----------------------------------------------------------------------- main

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bank", help="path to the bank JSON")
    ap.add_argument("--no-anchors", action="store_true",
                    help="the source has no addressable locations; do not require anchors")
    ap.add_argument("--no-files", action="store_true",
                    help="do not check that exercise files exist and contain the starter code")
    ap.add_argument("--draft", action="store_true",
                    help="the bank is newer than the page (before a first build, or while adding problems): "
                         "skip the built-page checks")
    ap.add_argument("--browser", action="store_true",
                    help="also load the built page in headless Chrome/Chromium if one is installed")
    ap.add_argument("--check-links", action="store_true",
                    help="also fetch each anchor URL and check that it loads and its #fragment exists")
    ap.add_argument("--template", default=os.path.join(here, "..", "templates", "quiz.html"))
    args = ap.parse_args()

    try:
        with open(args.bank, encoding="utf-8") as f:
            bank = json.load(f)
    except json.JSONDecodeError as e:
        print("FAIL  %s is not valid JSON: %s" % (args.bank, e))
        print("      (an unescaped LaTeX backslash such as \"\\u…\" or \"\\e…\" is a common cause)")
        sys.exit(1)
    except OSError as e:
        print("FAIL  cannot read bank: %s" % e)
        sys.exit(1)

    total = check_bank(bank, os.path.dirname(os.path.abspath(args.bank)),
                       anchors=not args.no_anchors, files=not args.no_files)
    if args.draft and (args.browser or args.check_links):
        sys.exit("validate_bank: --draft is for the bank before it is built; run --browser and --check-links "
                 "after build_quiz.py, without --draft")
    if args.draft:
        print("page: not checked (--draft). Build, then run again without --draft.")
        page = None
    else:
        page = check_built_page(bank, args.bank, args.template) if isinstance(bank, dict) else None
    if args.check_links and isinstance(bank, dict) and not fails:
        check_links(bank, os.path.dirname(os.path.abspath(args.bank)))
    if args.browser and page and not fails:
        check_browser(page, bank, total)
    elif args.browser and fails:
        print("browser: skipped until the failures below are fixed")

    for w in warns:
        print("WARN  " + w)
    for f in fails:
        print("FAIL  " + f)
    units = len(bank.get("units") or []) if isinstance(bank, dict) else 0
    print("%s: %d units, %d problems, %d failed checks, %d warnings"
          % ("FAILED" if fails else "OK", units, total, len(fails), len(warns)))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
