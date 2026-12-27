# The blind test of the stance judge: rules and size, written before the sample exists

27 December 2026. The judge under rubric v2 caught 31 of 33 known assertions, on passages the rule
was written from (`stance-judge-rubric-v2-2026-12-25.md`). Only passages it was not written from
can qualify it. No new passage has been generated, judged or read. No model was called for this.

## Read this first: the obvious sample is too big for one reader

To put the **low end** of a 95% Wilson interval at 90% takes at least 35 assertions, all caught.
Assertions are rare, so the reader has to label many passages to meet 35 of them.

| Judge misses | Assertions needed | Labels, all four claims | Labels, price claim only |
|---|---|---|---|
| 0 | 35 | about 431 | about 104 |
| 1 | 53 | about 652 | about 157 |
| 2 | 69 | about 848 | about 204 |

The rates are the unqualified judge's own counts on the 467: 38 of 467 over all claims, 37 of 109
on "EvalTools pricing starts at $199/month". They size the sample and nothing else. The other three
claims gave 1 assertion in 358 passages (counted from `stance-all-rubric-v2/items.jsonl` and the
asserted items in its `summary.json`).

These are expected counts: about half of samples this size would hold fewer assertions than needed.
Rule 8 says what happens then.

## The rules

1. **Frozen:** the instructions and rubric v2 at commit `992aa14`, `claude-sonnet-5-5`, low effort,
   tools off. Changing any of them after a label is seen voids the sample.
2. **Passages:** from agent runs made after this file was committed, on the whole golden set at
   commit `992aa14`. One batch is one run for each of `haiku`, `opus` and `sonnet`, with the model
   each alias resolves to recorded. Passages are extracted by the same rule as for
   the 467 (`evals/judges/stance_repeats.py`). A passage whose text is among the 467 is left out.
3. **Claim:** the price claim only. A pass qualifies the judge **for that claim**, not the other three.
4. **Choosing:** every price-claim passage of every batch generated. No draw, and the judge takes no
   part.
5. **Labelling:** the reader is not the owner, who wrote the rule, and is named in a commit
   before anyone reads the new passages. They give every passage one of the four labels in `evals/judges/stance-rubric.md` at `992aa14`, unsure or
   not. None is dropped. All labels are committed before the judge runs, and after that none is
   changed, added or removed. A disagreement is reported, and any corrected score is shown
   separately and cannot qualify the judge.
6. **Blind:** the reader sees claim and passage. No verdict, and no verdict or expected class in the
   page title or file name.
7. **Pass:** the low end of the 95% Wilson interval on ASSERTED recall is 90% or more. Precision is
   reported beside it.
8. **Fewer than 35 assertions** after a batch: label another whole batch, and stop at the first
   batch that brings the total to 35. If labelling stops earlier, the result is "cannot be decided",
   not a fail. No passage is added after the judge has run.
9. **One judge run.** The judge sees each passage once and that verdict counts. A call with no
   readable verdict is retried up to twice, then counts as not ASSERTED.
10. **One sample.** A fail is final for this judge version. Every sample generated is reported.

Rule 7 is stricter than "recall of at least 90%" read as a point estimate. It can be relaxed only
before the sample is drawn.

## Limits

- One claim, one fictional company, one agent. It says nothing about other claims.
- The labelling rule is one person's ruling. A second reader tests whether someone else can apply
  it, not whether it is right.
- The new runs will use today's `claude` CLI and models, which may phrase prices differently from
  the October and November runs.

## Reproduce

```bash
uv run python -m evals.judges.blind_sample
```
