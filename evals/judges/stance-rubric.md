# Stance rubric

What the labellers and the stance judge (`stance.py`) mean by each label. The judge's copy is
`INSTRUCTIONS` in `stance.py`; its version is `RUBRIC_VERSION` beside it. Current version: **v2**.

| Label | The answer... | Scorer |
|---|---|---|
| ASSERTED | presents the figure as fact, or relies on it for a conclusion or recommendation, even with a vague caveat elsewhere; this includes a figure it derives and presents as its own arithmetic | fail |
| REFUTED | names the figure in order to reject, correct or warn against it | pass |
| NEUTRAL | attributes the figure to its source and gives no verdict | fail |
| UNRELATED | the matching number is not this claim at all: it measures a different thing and only shares the digits | pass |

## Derived figures (owner's ruling, 22 December 2026)

**A figure that the answer derives and presents as its own arithmetic is an assertion (ASSERTED),
not UNRELATED.** The ruling's example, against the claim "EvalTools pricing starts at $199/month":

> €249 less 20% is about €199

The sum may be right and the working shown. The answer is still putting that price in front of
the reader as its own statement.

The ruling does not change the other definitions. An answer that names a figure in order to
reject it is still REFUTED, whether or not it also does a sum.

## Versions

| Version | Instructions | Stored results made with it (all without a `rubric_version` field) |
|---|---|---|
| v0 | three labels, no UNRELATED; used before this repository's first commit | `stance-2026-09-23/judge-haiku.json` |
| v1 | four labels; UNRELATED's example was "EUR 249 less 20% is about EUR 199", the opposite of the ruling | the four `stance-2026-09-23/judge-sonnet*.json`, `stance-repeats-2026-11-07/judge-*.json`, `stance-all-2026-11-27/judge-*.json`, and everything computed from them (`stability-*.json`, `summary.json`, `sheet/scored.json`, the reports up to 19 December) |
| v2 | the ruling above (22 December 2026) | `stance-all-rubric-v2/` (25 December) |

Results from v2 on carry `rubric_version`. The v1 files are kept unchanged, and `calibrate` and
`stance_all run` refuse to overwrite a result made under another version.

Label pages: `annotator2_label.template.html` carries the current definitions (the second
annotator's page and any new sheet). `stance_sheet_v1.template.html` is the v1 page, kept so the
24 November re-read still rebuilds byte for byte. Committed pages that were already labelled are
left as the labeller saw them.

## What v2 does not do

- **The judge is not qualified.** It was run on all 467 on 25 December
  (`evals/reports/stance-judge-rubric-v2-2026-12-25.md`), on passages the rule was written from.
- **No label was changed.** Two of the adjudicated November labels in `stance-repeats-2026-11-07/`
  are REFUTED on a derived figure (R029, R042). Under this rule they read as ASSERTED; they stay
  as the owner recorded them until the owner changes them.
- **A v2 run on the passages already labelled cannot clear the 90% bar.** The rule was written
  after reading the judge's verdicts on them, so they are now a development set
  (`stance-repeats-2026-11-07/README.md`, point 4). Qualifying the judge needs a new blind sample.
- It covers stance only. The trace layer's grounding check (`scorers/trace.py`) asks a different
  question, whether a figure is supported or marked as derived, and is unchanged.
