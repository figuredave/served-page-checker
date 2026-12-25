# SMOKE TEST — Served-Page Checker, real runs, 2026-12-25

Every output below is pasted from an actual run of `servedpagechecker.py` on the day it was built. Nothing is mocked. Both sample pages are invented examples saved as served copy.

## Run 1 — a complete served page, expected words present: CLEAN (exit 0)

```
SERVED-PAGE CHECKER - the copy the public gets
read 664 bytes of served copy
TITLE        PASS  served title: 'Winter Repair Workshop - Community Hall'
DESCRIPTION  PASS  meta description served, 107 characters
PICTURES     PASS  1 image(s) served, 1 with alt text
WORDS        PASS  63 words of real text served
NO DRAFT     PASS  no draft markers in the served copy
DRIFT        PASS  every expected line is in the served copy
RESULT: CLEAN - the public is served the real page
```

Exit code: 0

## Run 2 — a thin 'coming soon' page served to the public: 5 gaps (exit 1)

```
SERVED-PAGE CHECKER - the copy the public gets
read 137 bytes of served copy
TITLE        FAIL  no <title> in the served copy
DESCRIPTION  FAIL  no meta description is served
PICTURES     FAIL  1 image(s) served, 0 with alt text
WORDS        FAIL  8 words of real text served
NO DRAFT     FAIL  draft marker served to the public: 'coming soon'
RESULT: 5 GAP(S) - the served copy is not the page you think it is
```

Exit code: 1

## Run 3 — served copy missing: NOT-RUN (exit 2)

```
SERVED-PAGE CHECKER - the copy the public gets
NOT-RUN: could not read the served copy ([Errno 2] No such file or directory: 'missing.html')
RESULT: NOT-RUN - a checker measuring nothing proves nothing
```

Exit code: 2

## Notes from the build

- The checker reads only the saved served copy - never a dashboard, never a settings page - which is the whole point of the tool.
- DRIFT only runs when --expect is given; without it, that reading is skipped, not passed.
