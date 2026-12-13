#!/usr/bin/env python3
"""Read a web page for study-drills: its linkable ids, its links, or its text.

    python3 page_outline.py https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html
    python3 page_outline.py saved-page.html --all
    python3 page_outline.py https://doc.rust-lang.org/book/toc.html --links
    python3 page_outline.py <url> --text --section more-on-lists -o <scratch>/source.txt

Use it while ingesting a web source, to plan units and to pick anchor
fragments that really exist: an anchor URL is the page URL plus "#" plus one
of these ids. By default only headings and the structural elements authors
mark up are listed (sections, articles, figures, definitions, theorems,
exercises); --all lists every id on the page.

Ids often sit on an element that encloses the heading (a <section> or
<article>) rather than on the heading itself. That is fine: any id works as
a link target.

--links lists the page's links instead (address and link text, in page
order, navigation included): use it on a table of contents or a chapter's
landing page to find the pages of a book or docs site.

--text prints the page as plain text instead: headings as Markdown headings,
code blocks indented, and a line "[#id]" wherever an anchor could point, so
the text and the anchor fragments come from one read. --section KEY keeps
only that section (up to the next heading of the same or a higher level);
KEY is an id or part of a heading's text, and the option can be repeated.
-o FILE also saves the text, which is what the checker reads as the source;
a text over 8,000 characters is saved and only its headings are printed.
"""
import argparse
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

STRUCTURAL = {"h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "figure", "dt", "details", "aside"}
SKIP = {"script", "style", "nav", "header", "footer", "svg", "noscript", "template"}
VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "area", "base", "col", "embed", "track"}


class Outline(HTMLParser):
    def __init__(self, everything):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.everything = everything
        self.rows = []      # [tag, id, text so far]
        self.open = []      # rows still collecting text
        self.skip = 0
        self.stack = []

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        self.stack.append(tag)
        if tag in SKIP:
            self.skip += 1
        if self.skip:
            return
        a = dict(attrs)
        ident = a.get("id") or (a.get("name") if tag == "a" else None)
        if not ident or re.match(r"^mw[\w-]{1,5}$", ident):  # Wikipedia's generated ids change between edits
            return
        if self.everything or wanted_id(tag, a):
            row = [tag, ident, ""]
            self.rows.append(row)
            self.open.append(row)

    def handle_endtag(self, tag):
        while self.stack:
            t = self.stack.pop()
            if t in SKIP:
                self.skip -= 1
            if t == tag:
                break

    def handle_data(self, data):
        if self.skip:
            return
        text = re.sub(r"\s+", " ", data)
        if not text.strip():
            return
        for row in self.open:
            row[2] += text
        self.open = [r for r in self.open if len(r[2]) < 90]


BLOCK = {"p", "div", "li", "tr", "pre", "section", "article", "blockquote", "dt", "dd", "table", "ul", "ol",
         "dl", "figure", "figcaption", "details", "summary", "h1", "h2", "h3", "h4", "h5", "h6"}


def wanted_id(tag, attrs):
    """The id of an element worth listing as an anchor target, or None."""
    ident = attrs.get("id") or (attrs.get("name") if tag == "a" else None)
    if not ident or re.match(r"^mw[\w-]{1,5}$", ident):
        return None
    if tag in STRUCTURAL or re.search(
            r"theorem|proposition|lemma|definition|exercise|example|corollary|remark|heading|para",
            attrs.get("class") or ""):
        return ident
    return None


class Text(HTMLParser):
    """The page as entries: ("id", ident), ("h", level, text), ("t", text)."""

    def __init__(self):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.out, self.cur, self.stack = [], "", []
        self.skip = self.pre = self.head = 0

    def flush(self):
        text, self.cur = self.cur, ""
        if self.pre:
            text = text.strip("\n")
            if text.strip():
                self.out.append(("t", "\n".join("    " + ln for ln in text.split("\n"))))
            return
        text = re.sub(r"\s+", " ", text).strip()
        if self.head:
            text = text.rstrip("¶#").strip()
            if text:
                self.out.append(("h", self.head, text))
        elif text and text != "-":
            self.out.append(("t", text))

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if tag == "br":
                self.cur += "\n" if self.pre else " "
            return
        self.stack.append(tag)
        if tag in SKIP:
            self.skip += 1
        if self.skip:
            return
        ident = wanted_id(tag, dict(attrs))
        if tag in BLOCK or ident:
            self.flush()
        if ident:
            self.out.append(("id", ident))
        if re.match(r"h[1-6]$", tag):
            self.head = int(tag[1])
        elif tag == "pre":
            self.pre += 1
        elif tag == "li":
            self.cur = "- "
        elif tag in ("td", "th") and self.cur.strip():
            self.cur += " | "

    def handle_endtag(self, tag):
        if tag in BLOCK and not self.skip:
            self.flush()
        while self.stack:
            t = self.stack.pop()
            if t in SKIP:
                self.skip -= 1
            elif re.match(r"h[1-6]$", t):
                self.head = 0
            elif t == "pre":
                self.pre = max(0, self.pre - 1)
            if t == tag:
                break

    def handle_data(self, data):
        if not self.skip:
            self.cur += data


def section(entries, key):
    """The entries of one section: from its [#id] (or heading) up to the next heading of the same
    or a higher level. key is an id, or part of a heading's text."""
    start = next((i for i, e in enumerate(entries) if e[0] == "id" and e[1] == key), None)
    if start is None:
        want = key.casefold()
        hits = [i for i, e in enumerate(entries) if e[0] == "h" and want in e[2].casefold()]
        exact = [i for i in hits if entries[i][2].casefold() == want]
        hits = exact or hits
        if len(hits) != 1:
            heads = "\n".join("  %s%s" % ("#" * e[1] + " " + e[2],
                                          "   [#%s]" % entries[i - 1][1] if i and entries[i - 1][0] == "id" else "")
                              for i, e in enumerate(entries) if e[0] == "h")
            sys.exit("page_outline: %s section matches %r. The page's headings:\n%s"
                     % ("more than one" if hits else "no", key, heads))
        start = hits[0]
        while start and entries[start - 1][0] == "id":
            start -= 1
    first = next((i for i in range(start, len(entries)) if entries[i][0] == "h"), None)
    if first is None:
        return entries[start:]
    end = next((i for i in range(first + 1, len(entries))
                if entries[i][0] == "h" and entries[i][1] <= entries[first][1]), len(entries))
    while end > first and entries[end - 1][0] == "id":
        end -= 1
    return entries[start:end]


def render(entries):
    lines = []
    for e in entries:
        if e[0] == "id":
            lines.append("[#%s]" % e[1])
        elif e[0] == "h":
            lines.append("%s %s\n" % ("#" * e[1], e[2]))
        else:
            lines.append(e[1] + "\n")
    return "\n".join(lines).rstrip() + "\n"


class Links(HTMLParser):
    def __init__(self, base):
        HTMLParser.__init__(self, convert_charrefs=True)
        self.base, self.rows, self.cur, self.skip = base, [], None, 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg", "template"):
            self.skip += 1
        href = dict(attrs).get("href") if tag == "a" else None
        if href and not self.skip and not re.match(r"\s*(#|javascript:|mailto:|data:)", href):
            self.cur = [urllib.parse.urljoin(self.base, href.strip()) if self.base else href.strip(), ""]
            self.rows.append(self.cur)

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "template") and self.skip:
            self.skip -= 1
        if tag == "a":
            self.cur = None

    def handle_data(self, data):
        if self.cur is not None and not self.skip:
            self.cur[1] += re.sub(r"\s+", " ", data)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("page", help="URL or path of a saved HTML file")
    ap.add_argument("--all", action="store_true", help="list every id, not only headings and structural elements")
    ap.add_argument("--links", action="store_true", help="list the page's links (for a table of contents) instead of its ids")
    ap.add_argument("--text", action="store_true", help="print the page's text with [#id] markers instead of its ids")
    ap.add_argument("--section", action="append", metavar="KEY", help="with --text: only this section, by id or heading text (repeatable)")
    ap.add_argument("-o", "--out", help="with --text: write the text to this file")
    args = ap.parse_args()

    if re.match(r"https?:", args.page):
        url = urllib.parse.quote(args.page, safe=":/?&=%@+,;~()!*'#")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; study-drills-outline)"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                html = r.read().decode("utf-8", "replace")
        except Exception as e:  # network errors of any kind: report and stop
            sys.exit("page_outline: cannot fetch %s: %s" % (args.page, e))
    else:
        with open(args.page, encoding="utf-8", errors="replace") as f:
            html = f.read()

    if args.links:
        lp = Links(args.page if re.match(r"https?:", args.page) else "")
        lp.feed(html)
        seen, n = set(), 0
        for href, text in lp.rows:
            if href in seen:
                continue
            seen.add(href)
            n += 1
            print("%-78s %s" % (href, text.strip()[:80]))
        if not n:
            sys.exit("page_outline: no links found")
        print("\n%d links" % n, file=sys.stderr)
        return

    if args.text:
        tp = Text()
        tp.feed(html)
        tp.flush()
        entries = tp.out
        if args.section:
            entries = [e for ident in args.section for e in section(tp.out, ident)]
        text = render(entries)
        if not text.strip():
            sys.exit("page_outline: no text found on the page")
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(text)
            if len(text) > 8000:  # long output gets cut off by the caller: show the outline, point at the file
                for i, e in enumerate(entries):
                    if e[0] == "h":
                        ident = entries[i - 1][1] if i and entries[i - 1][0] == "id" else ""
                        print("%s %s%s" % ("#" * e[1], e[2], "   [#%s]" % ident if ident else ""))
                print("\nwrote %s (%d characters): too long to print here, read that file" % (args.out, len(text)))
                return
            print(text, end="")
            print("\n(the text above is saved as %s, %d characters)" % (args.out, len(text)))
            return
        print(text, end="")
        return

    parser = Outline(args.all)
    parser.feed(html)
    if not parser.rows:
        sys.exit("page_outline: no ids found%s" % ("" if args.all else " (try --all)"))
    for tag, ident, text in parser.rows:
        print("#%-48s %-8s %s" % (ident, "<%s>" % tag, text.strip()[:80]))
    print("\n%d linkable ids" % len(parser.rows), file=sys.stderr)


if __name__ == "__main__":
    main()
