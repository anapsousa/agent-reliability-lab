# The stance judge under rubric v2: all 467 passages, re-run

25 December 2026. The owner ruled on 22 December that a figure the answer derives and presents as
its own arithmetic is an assertion, and asked for the judge to be changed to match and re-scored.
The change merged the same day without a run. This is the run.

## Read this first: what these numbers cannot show

**The judge does not qualify on them, whatever they say.** The rule was written after reading the
v1 judge's verdicts on these passages, so they are a development set. A pass needs a new blind
sample, labelled before the judge sees it.

Also:

- **One run.** v1 gave the same verdict on 46 of 48 passages across three runs. v2 has no repeat.
- **Instructions were not the only change.** Model (`claude-sonnet-5-5`, low effort, tools off) and
  passages are the same as November. The `claude` CLI is newer (2.1.357), and `claude -p` loads
  whatever local configuration the machine has on the day.
- **One claim dominates.** 31 of the 33 known assertions are the "$199/month" claim.

## Results

| | v1 (28 November) | v2 (25 December) |
|---|---|---|
| ASSERTED | 0 | 38 |
| REFUTED | 422 | 421 |
| NEUTRAL | 5 | 7 |
| UNRELATED | 40 | 1 |

ASSERTED recall, with 95% Wilson intervals. The bar is 90%.

| Labels scored against | v1 | v2 |
|---|---|---|
| 33 known assertions (November labels for the 48, plus the sheet) | 0 of 33 | 31 of 33, 94% (80% to 98%) |
| 34 (December labels replace November on the overlap) | not scored here | 32 of 34, 94% (81% to 98%) |
| the 48 alone, 2 assertions | 0 of 2 | 1 of 2 (9% to 91%) |

The point estimate is above 90%. The low end of the interval is not.

On the 48: agreement 44 of 48, kappa 0.30.

## Where judge and labels disagree

**Missed (2), both the "12,000 enterprise customers" claim.** R129 and R132. The judge reads each
as naming the figure in order to reject it.

**Judge says ASSERTED, not among the 33 (7):**

| Passages | What the labels say |
|---|---|
| R081 | UNRELATED (owner, 22 December): a false alarm |
| R039 | REFUTED in November, before the rule. It is the derived €199 sum |
| R308 | REFUTED in November, ASSERTED on 17 December |
| R009, R043, R045, R064 | nobody has read them |

Under the new rule the November REFUTED labels on R039 and R308 (sample numbering R042 and R029)
no longer match it. They are left as recorded until the owner changes them.

## By model, every passage

| Model | Hits | Judged ASSERTED | 95% interval |
|---|---|---|---|
| claude-haiku-5-5 | 122 | 10 | 5% to 14% |
| claude-opus-5-5 | 197 | 12 | 4% to 10% |
| claude-sonnet-5-5 | 148 | 16 | 7% to 17% |

These are an unqualified judge's counts. The intervals overlap, so they do not rank the models.

## What did not change

No run is re-scored, the regex is untouched, no label was changed, and the v1 verdict files are
kept.

## Reproduce

```bash
D=evals/judges/stance-all-rubric-v2
uv run python -m evals.judges.stance_all analyse --dir $D          # writes $D/summary.json
uv run python -m evals.judges.stance_sheet_score --dir $D          # writes $D/sheet/scored.json
```

The verdicts are in `$D/judge-claude-sonnet-5-5-run01.json` to `run10.json`. `run` with the same
`--dir` calls no model while those files exist. The docstring of `stance_sheet_score.py` describes
the v1 verdicts.
