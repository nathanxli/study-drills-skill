#!/usr/bin/env python3
"""Build a quiz page: bank.json + templates/quiz.html -> <quiz>.html

    python3 build_quiz.py path/to/bank.json            # writes next to the bank
    python3 build_quiz.py path/to/ch04.bank.json -o path/to/ch04.html
    python3 build_quiz.py --extract path/to/quiz.html -o path/to/bank.json   # recover a lost bank

The output name defaults to the basename of the bank's "file" field
("ownership-drills/quiz.html" -> quiz.html), written into the bank's folder.

Only the JSON inside <script id="bank"> is replaced. Everything else in the
template is copied byte for byte, so never edit the built HTML by hand:
change bank.json and rebuild.
"""
import argparse
import json
import os
import re
import sys

BANK_RE = re.compile(
    r'(<script type="application/json" id="bank">)(.*?)(</script>)', re.S
)


def embed(bank):
    """Serialise the bank so it cannot end or confuse the <script> element."""
    text = json.dumps(bank, ensure_ascii=False, indent=2)
    # "</" could close the script tag; "<!--" could open an HTML comment state.
    # Both replacements are valid JSON escapes, so JSON.parse sees the original.
    return text.replace("</", "<\\/").replace("<!--", "\\u003c!--")


def extract(html):
    """Return the bank object embedded in a built page (or the template)."""
    found = BANK_RE.findall(html)
    if len(found) != 1:
        raise ValueError(
            'expected exactly one <script type="application/json" id="bank"> block, found %d'
            % len(found)
        )
    return json.loads(found[0][1])


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("bank", help="path to the bank JSON (with --extract: a built page)")
    ap.add_argument("-o", "--out", help="output path")
    ap.add_argument("--extract", action="store_true",
                    help="reverse: write the bank embedded in a built page back out as JSON")
    ap.add_argument(
        "--template",
        default=os.path.join(here, "..", "templates", "quiz.html"),
        help="template path (default: the skill's templates/quiz.html)",
    )
    args = ap.parse_args()

    if args.extract:
        try:
            with open(args.bank, encoding="utf-8") as f:
                bank = extract(f.read())
        except (OSError, ValueError) as e:
            sys.exit("build_quiz: cannot extract a bank from %s: %s" % (args.bank, e))
        text = json.dumps(bank, ensure_ascii=False, indent=2) + "\n"
        if args.out:
            if os.path.exists(args.out):
                sys.exit("build_quiz: %s already exists; not overwriting it" % args.out)
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(text)
            print("extracted bank to %s" % args.out)
        else:
            sys.stdout.write(text)
        return

    try:
        with open(args.bank, encoding="utf-8") as f:
            bank = json.load(f)
    except json.JSONDecodeError as e:
        sys.exit("build_quiz: %s is not valid JSON: %s" % (args.bank, e))
    except OSError as e:
        sys.exit("build_quiz: cannot read bank: %s" % e)
    if not isinstance(bank, dict) or not isinstance(bank.get("units"), list):
        sys.exit('build_quiz: the bank must be an object with a "units" list')

    try:
        with open(args.template, encoding="utf-8") as f:
            template = f.read()
    except OSError as e:
        sys.exit("build_quiz: cannot read template: %s" % e)
    if len(BANK_RE.findall(template)) != 1:
        sys.exit("build_quiz: template has no single bank <script> block: %s" % args.template)

    out = args.out
    if not out:
        name = os.path.basename(str(bank.get("file") or "")) or "quiz.html"
        out = os.path.join(os.path.dirname(os.path.abspath(args.bank)), name)

    payload = embed(bank)
    # A function replacement keeps backslashes in the payload literal.
    html = BANK_RE.sub(lambda m: m.group(1) + "\n" + payload + "\n" + m.group(3), template)

    if extract(html) != bank:
        sys.exit("build_quiz: internal error, embedded bank does not round-trip")

    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    n = sum(len(u.get("problems") or []) for u in bank["units"])
    print("built %s (%d units, %d problems)" % (out, len(bank["units"]), n))


if __name__ == "__main__":
    main()
