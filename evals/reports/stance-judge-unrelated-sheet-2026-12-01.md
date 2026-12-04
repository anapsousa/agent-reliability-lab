# A label sheet for the passages the stance judge called UNRELATED (1 Dec 2026)

**Outcome:** I built the sheet that PR 14's report offered as the one way to get an answer from
the judge's run. Nothing is labelled, nothing is re-scored, the regex is unchanged, and no model
was called. This is a stacked change: it sits on PR 14's branch (`quota-sweep/2026-11-28-b`),
so merge PR 14 first.

## Why this sheet

The judge read all 467 passages and called none ASSERTED, but it missed both known assertions
(0 of 2), so it has not met the 90% bar (`stance-judge-all-467-2026-11-28.md`). One of the two
misses (R009) was a "$199/month" passage the judge called UNRELATED. Of the 36 unlabelled passages
the judge called UNRELATED, 33 are that one claim ("EvalTools pricing starts at $199/month"),
the other 3 are "91% of AI agents fail..." (2) and "$40M in annual recurring revenue" (1).
If a human reads these, the repeat runs' ASSERTED count stops depending on a judge with a known
blind spot, for the one category where it is known.

## What is on the sheet

45 passages, claim and passage only, renamed `U01`-`U45` and shuffled with a fixed seed
(20261201): the 36 unlabelled UNRELATED passages, plus 9 judged-REFUTED unlabelled passages that
make the same claims, so the sheet is not all one kind. Four options (the re-read sheet's
template). Decoys are drawn only from claims that also appear among the UNRELATED ones; there
were no unlabelled REFUTED "$199" passages to draw, so the "$199" items (33) are all
judged-UNRELATED. A labeller can infer that if they think about it; the sheet cannot hide it.

- Open: `evals/judges/stance-all-2026-11-27/sheet/label.html` on branch `quota-sweep/2026-12-01-api`
  (`git show quota-sweep/2026-12-01-api:evals/judges/stance-all-2026-11-27/sheet/label.html`).
- Do not open `sheet/key.json` before labelling: it holds the judge's verdict and the `R###` id.
- Rebuild: `python -m evals.judges.stance_all sheet` (refuses once `sheet/labels.json` exists).
- Nothing reads `sheet/labels.json` yet. Mapping labels back and re-scoring is Ana's decision,
  as in PR 14.

## Checks

- `pytest`: 328 passed (one new test: the sheet holds only unlabelled passages, shows no verdict
  and no original id). `ruff check` clean.
- No secrets in the diff (scan on staged files before commit).

## Limits

- It only reads UNRELATED passages and a few decoys; the 378 REFUTED are not re-read. If the judge
  also turned an assertion into REFUTED (as it did with R013), this sheet does not find it.
- Reading 45 passages is a human cost I have put on Ana; the lab's weekly job otherwise is the post.
