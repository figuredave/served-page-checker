#!/usr/bin/env python3
"""SERVED-PAGE CHECKER - read the page the public actually gets.

Every page exists twice. There is the copy you edit - the settings
copy, the dashboard preview, the draft you are sure you published. And
there is the copy the world is served: what a stranger's browser
actually receives. The two are not always the same page. Caches hold
old versions, publishes half-land, a title you fixed in the editor
never reaches the served copy.

This checker reads ONLY the served copy. You save the page exactly as
a visitor receives it (view-source, or your browser's "save page"),
and the checker reads that file and reports what a stranger truly
gets:

  TITLE        - a page title is served, and says something
  DESCRIPTION  - a meta description is served for search results
  PICTURES     - images are served, and carry alt text for readers
                 and search engines
  WORDS        - real text is served, not an empty shell waiting on
                 scripts
  NO DRAFT     - no draft / unpublished / coming-soon markers leak
                 into the served copy
  DRIFT        - if you give it the words you EXPECT (a plain text
                 file), it checks they actually made it into the
                 served copy

A file that cannot be read, or holds no HTML at all, reports NOT-RUN:
a checker measuring nothing proves nothing.

Usage:
  python3 servedpagechecker.py SERVED.html [--expect EXPECTED.txt]

Exit codes: 0 = CLEAN, 1 = gaps found, 2 = NOT-RUN.
Pure standard library. No network - it reads the saved served copy,
never the settings copy, never a dashboard.
"""

import re
import sys
from html.parser import HTMLParser


class Served(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.meta_desc = ""
        self.images = 0
        self.images_alt = 0
        self.text = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta" and \
                (attributes.get("name") or "").lower() == "description":
            self.meta_desc = attributes.get("content") or ""
        elif tag == "img":
            self.images += 1
            if (attributes.get("alt") or "").strip():
                self.images_alt += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        self.text.append(data)


DRAFT_MARKS = ("coming soon", "under construction", "draft version",
               "unpublished", "lorem ipsum")


def not_run(reason):
    """The NOT-RUN report: header, the reason, the RESULT line.
    Returns the NOT-RUN exit code."""
    print("SERVED-PAGE CHECKER - the copy the public gets")
    print("NOT-RUN: %s" % reason)
    print("RESULT: NOT-RUN - a checker measuring nothing proves nothing")
    return 2


USAGE = ("usage: servedpagechecker.py SERVED.html "
         "[--expect EXPECTED.txt]")


def usage():
    print(USAGE)
    return 2


def main(argv):
    args = list(argv[1:])
    expect_path = None
    if "--expect" in args:
        i = args.index("--expect")
        if i + 1 >= len(args):
            return usage()
        expect_path = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1:
        return usage()
    try:
        raw = open(args[0], encoding="utf-8", errors="replace").read()
    except Exception as exc:
        return not_run("could not read the served copy (%s)" % exc)
    if "<html" not in raw.lower() and "<body" not in raw.lower():
        return not_run("the file holds no HTML - it is not a served page")
    page = Served()
    page.feed(raw)
    words = " ".join(" ".join(page.text).split())
    print("SERVED-PAGE CHECKER - the copy the public gets")
    print("read %d bytes of served copy" % len(raw))
    gaps = 0

    def row(name, ok, evidence):
        nonlocal gaps
        print("%-12s %-4s  %s" % (name, "PASS" if ok else "FAIL", evidence))
        if not ok:
            gaps += 1

    row("TITLE", bool(page.title.strip()),
        "served title: %r" % page.title.strip()[:60] if page.title.strip()
        else "no <title> in the served copy")
    row("DESCRIPTION", bool(page.meta_desc.strip()),
        "meta description served, %d characters" % len(page.meta_desc)
        if page.meta_desc.strip() else "no meta description is served")
    if page.images:
        row("PICTURES", page.images_alt == page.images,
            "%d image(s) served, %d with alt text"
            % (page.images, page.images_alt))
    else:
        row("PICTURES", False, "no images in the served copy")
    row("WORDS", len(words.split()) >= 30,
        "%d words of real text served" % len(words.split()))
    words_lower = words.lower()
    leaks = [mark for mark in DRAFT_MARKS if mark in words_lower]
    row("NO DRAFT", not leaks,
        "no draft markers in the served copy" if not leaks
        else "draft marker served to the public: %r" % leaks[0])
    if expect_path:
        try:
            expected = open(expect_path).read().strip()
        except Exception as exc:
            print("%-12s %-4s  could not read the expected words (%s)"
                  % ("DRIFT", "FAIL", exc))
            gaps += 1
        else:
            missing = [line.strip() for line in expected.splitlines()
                       if line.strip()
                       and line.strip().lower() not in words_lower]
            row("DRIFT", not missing,
                "every expected line is in the served copy" if not missing
                else "%d expected line(s) missing from the served copy, "
                     "first: %r" % (len(missing), missing[0][:50]))
    if gaps:
        print("RESULT: %d GAP(S) - the served copy is not the page you "
              "think it is" % gaps)
        return 1
    print("RESULT: CLEAN - the public is served the real page")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
