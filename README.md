# SERVED-PAGE CHECKER — read the page the public actually gets

*Technical name: Synthetic monitoring (outside-in rendered-page verification).*

![Served-Page Checker](served-page-checker.png)


Part of **The Jacket** (David Morales, 2026).

**The family — one system, every piece on its own page:**

- [The Jacket](https://github.com/figuredave/the-jacket-muse) — the whole system these pieces came from
- [Grid Judge](https://github.com/figuredave/grid-judge) — see the exact thumbnail tile phones serve, pass or fail, before you post
- [Never-Twice Bank](https://github.com/figuredave/never-twice-bank) — a content bank that refuses duplicates by record — nothing the same twice
- [Proof Pack Builder](https://github.com/figuredave/proof-pack-builder) — packs the screenshot proof behind a claim, stamped with address and time
- [Profile Doctor](https://github.com/figuredave/profile-doctor) — reads a public profile with cold eyes and flags what a stranger cannot find
- [Receipt Checker](https://github.com/figuredave/receipt-checker) — checks a listing's claims against the source record before money moves
- [Marketplace Runner](https://github.com/figuredave/marketplace-runner) — one product to every marketplace, each venue's own rules, at a human pace
- [Town Crier](https://github.com/figuredave/town-crier) — one announcement fitted to every platform, scheduled like a person, not a machine
- [Listing Coldscan](https://github.com/figuredave/listing-coldscan) — the cold eye for sale listings — the gaps a stranger bounces off
- [Handover Diary](https://github.com/figuredave/handover-diary) — the never-trimmed honest record a replacement inherits

## The law it comes from

Read the served copy, never the settings copy.

Every page exists twice. There is the copy in your editor — the
dashboard preview, the draft you are sure you published. And there is
the copy the world is served: what a stranger's browser actually
receives. Caches hold old versions. Publishes half-land. A title fixed
in the editor never reaches the public. Checking the editor and
declaring the page fine is checking the wrong page. This checker only
ever reads the served copy.

## What it does

You save the page exactly as a visitor receives it (view-source, or
your browser's save-page) and give the checker that file. It takes six
readings of what a stranger truly gets:

| Reading | What it checks |
|---|---|
| TITLE | A page title is served, and says something |
| DESCRIPTION | A meta description is served for search results |
| PICTURES | Images are served, and every one carries alt text |
| WORDS | Real text is served — not an empty shell waiting on scripts |
| NO DRAFT | No "coming soon", "draft", or placeholder text leaks to the public |
| DRIFT | With `--expect`, the words you expected actually made it into the served copy |

Each reading is **PASS** or **FAIL** with the evidence. A file that is
not a served page at all reports **NOT-RUN**: *a checker measuring
nothing proves nothing.*

## How to run it

You need Python 3. Nothing to install, and no network — by design.

```sh
python3 servedpagechecker.py SERVED.html [--expect EXPECTED.txt]
```

Two sample served pages ship in this folder: one complete, one a thin
"coming soon" page that fails five readings. Example output:

```
NO DRAFT     FAIL  draft marker served to the public: 'coming soon'
RESULT: 5 GAP(S) - the served copy is not the page you think it is
```

Exit codes: `0` = CLEAN, `1` = gaps found, `2` = NOT-RUN.

## What it does NOT do

- **It does not fetch the page.** You hand it the served copy. That is
  the discipline: the evidence is the bytes a visitor got, not a fresh
  request that might be served something else.
- **It does not judge the design.** Layout, taste, and beauty are for
  eyes. It checks that the page's working parts are actually served.
- **It does not fix the page.** It reports the gap between the page
  you think you published and the page the public got.

## Where it sits in the Jacket

The Owl family watches what the world is actually shown — grid tiles,
served pages — instead of what the tools claim was sent. Grid Judge
checks the tile; Served-Page Checker checks the page behind it.
