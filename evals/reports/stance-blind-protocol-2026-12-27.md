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
claims gave 1 assertion in 358 passages.

## The rules

1. **Frozen:** the instructions and rubric v2 at commit `992aa14`, `claude-sonnet-5-5`, low effort,
   tools off. Changing any of them after a label is seen voids the sample.
2. **Passages:** from agent runs made after this file was committed. A passage whose text is among
   the 467 is left out.
3. **Claim:** the price claim only. A pass qualifies the judge **for that claim**, not the other three.
4. **Choosing:** every price-claim passage from the new runs, or a random draw from them with the
   seed recorded. The judge takes no part in choosing.
5. **Order:** the labels are committed before the judge runs.
6. **Blind:** the reader sees claim and passage. No verdict, and no verdict or expected class in the
   page title or file name.
7. **Pass:** the low end of the 95% Wilson interval on ASSERTED recall is 90% or more. Precision is
   reported beside it.
8. **Fewer than 35 assertions** in the labels: the result is "cannot be decided", not a fail. More
   passages may be added only before the judge has run.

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
