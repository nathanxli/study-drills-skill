#!/usr/bin/env python3
"""List the linkable places on a web page: every element id with the text that follows it.

    python3 page_outline.py https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html
    python3 page_outline.py saved-page.html --all

Use it while ingesting a web source, to plan units and to pick anchor
fragments that really exist: an anchor URL is the page URL plus "#" plus one
of these ids. By default only headings and the structural elements authors
mark up are listed (sections, articles, figures, definitions, theorems,
exercises); --all lists every id on the page.

Ids often sit on an element that encloses the heading (a <section> or
<article>) rather than on the heading itself. That is fine: any id works as
a link target.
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
        cls = a.get("class") or ""
        wanted = self.everything or tag in STRUCTURAL or re.search(
            r"theorem|proposition|lemma|definition|exercise|example|corollary|remark|heading|para", cls)
        if wanted:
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


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("page", help="URL or path of a saved HTML file")
    ap.add_argument("--all", action="store_true", help="list every id, not only headings and structural elements")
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

    parser = Outline(args.all)
    parser.feed(html)
    if not parser.rows:
        sys.exit("page_outline: no ids found%s" % ("" if args.all else " (try --all)"))
    for tag, ident, text in parser.rows:
        print("#%-48s %-8s %s" % (ident, "<%s>" % tag, text.strip()[:80]))
    print("\n%d linkable ids" % len(parser.rows), file=sys.stderr)


if __name__ == "__main__":
    main()
