# Seeded good-first-issues for reel-idea-engine

These are real, small, scoped issues to file on GitHub once the repo
exists. File them one at a time (not all at once), label each
`good first issue`, and keep each one finishable in a single PR.
Do not file fake issues — each of these is a genuine gap in the
package as shipped in v0.1.0.

1. **A sixth idea template** — add one more template to
   `IDEA_TEMPLATES` (hook, twist, presentation, send reason, footage),
   with a test that `make_ideas` still returns exactly 5 ideas and
   the new template appears when the list rotates.
   Labels: `good first issue`, `enhancement`.
2. **`pick_best` should score, not just prefer one hook** — today it
   returns the year-end idea if present, else #1. Score each idea
   (e.g. +1 for a send reason that names a person, +1 for a twist
   that changes the ending) and pick the highest, with tests.
   Labels: `good first issue`, `enhancement`.
3. **Trend with no stage should say so** — a trend dict without
   `stage` today shows `None` in the CLI output. Print "unknown"
   instead, with a test.
   Labels: `good first issue`, `bug`.
4. **Example trends.json in the repo** — `examples/trends.json`
   exists, but the README does not walk through running the CLI on
   it. Add a README section with the exact commands and output, and
   a CLI test.
   Labels: `good first issue`, `documentation`.
5. **Duplicate hooks across runs** — the same 5 templates come out
   every time. Add a `--shuffle` flag (seeded, so it is repeatable)
   that rotates the template order, with a test.
   Labels: `good first issue`, `enhancement`.
6. **Validate the trends file on the CLI** — a trends JSON that is a
   list instead of a dict today crashes with a confusing error.
   Raise a clear message ("trends file must be an object with
   fresh_rising or trends"), with a test.
   Labels: `good first issue`, `bug`.
7. **A mechanic for a new trend** — add one more entry to `MECHANICS`
   (a real trend from this month, with its shape in one line), with
   a test that `describe_mechanic` returns it.
   Labels: `good first issue`, `enhancement`.
8. **`--pick` should list valid numbers on error** — `--pick 9` today
   raises a ValueError with a traceback. Catch it in the CLI and
   print "pick a number from 1 to 5", with a test.
   Labels: `good first issue`, `bug`.
