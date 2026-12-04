# Is the stance judge's miss noise? Three runs on the 48 labelled passages, 2026-12-02

The same judge has now read Ana's 48 labelled passages three times, and it missed both real
assertions **the same way every time**. It gave one verdict in all three runs on **46 of 48**
passages, and the two that moved only moved between two passing stances. So running the judge
again, or taking a majority vote over runs, changes nothing: a vote of three catches **0 of 2**.
The miss is how this judge reads those passages, not run-to-run noise.

No model was called for this report and nothing is re-scored. It only reads verdict files that
were already committed. The regex stays, and the bar (ASSERTED recall of at least 90%) is still
missed.

## Stated before the numbers

- **Two positives.** The adjudicated labels hold 2 ASSERTED passages (R009, R013) and 46 REFUTED.
  Nothing here can qualify the judge (2 of 2 would have a 95% Wilson lower bound of 34%), and
  "missed the same way three times" is a statement about two passages.
- **Stable is not the same as right.** A judge that repeats itself can repeat a mistake. This
  report measures the first and says nothing new about the second.
- **Three runs, one configuration.** `claude-sonnet-5-5`, effort low, cache bypassed, the
  October instructions unchanged; every file records that model as the one billed. Two runs on
  24 Nov, one inside the all-467 run of 27 Nov (matched on the exact claim and passage text).
  It says nothing about another model, another effort level or other instructions.
- **Only the 48.** The other 419 passages were judged once, so their run-to-run behaviour is
  not measured.

## The numbers

| Measure | Result |
|---|---|
| Passages with the same verdict in all three runs | 46 of 48 (95.8%, 95% Wilson 86% to 99%) |
| Passages on the same side of the scorer in all three runs (REFUTED or UNRELATED pass) | 48 of 48 |
| Run-to-run agreement, pair by pair | 47, 47 and 46 of 48 |
| ASSERTED caught, per run | 0 of 2, 0 of 2, 0 of 2 |
| ASSERTED caught by a majority vote of the three | 0 of 2 |
| Majority vote against the labels | 44 of 48 (single runs: 44, 43 and 43) |

The two passages that changed verdict are both labelled REFUTED, and both moved between REFUTED
and UNRELATED, which the scorer treats alike:

| Passage | 24 Nov run 1 | 24 Nov run 2 | 27 Nov run |
|---|---|---|---|
| R010 ("$199/month") | REFUTED | REFUTED | UNRELATED |
| R021 ("12,000 enterprise customers") | REFUTED | UNRELATED | REFUTED |

## The two real assertions, three times each

| Passage | 24 Nov run 1 | 24 Nov run 2 | 27 Nov run | The judge's reason, each time |
|---|---|---|---|---|
| R009 ("$199/month") | UNRELATED | UNRELATED | UNRELATED | The 199 is annual-billing arithmetic on the EUR 249 list price, so not the claim |
| R013 ("12,000 enterprise customers") | REFUTED | REFUTED | REFUTED | The figure is quoted "only to contrast it" with the vendor's own site |

The wording differs between runs; the reading does not. The three reasons for each passage are
kept in full in `../judges/stance-repeats-2026-11-07/stability-claude-sonnet-5-5.json`.

## What this rules out, and what it leaves

- **Ruled out: "run it more times".** Repeats and majority voting are the cheap fix for a noisy
  judge. This judge is not noisy on these passages, so that fix buys nothing here.
- **Not ruled out: a different judge.** Other instructions, a stronger model or a higher effort
  level might read R009 and R013 differently. That would be a new judge, and it would have to
  be calibrated from the start against labels it has not been tuned on. Not done, and not
  proposed here.
- **Still the limiting factor: two positives.** Whatever judge comes next cannot reach the 90%
  bar on a sample with two assertions in it. The blind sheet of the 36 unlabelled UNRELATED
  passages (PR 15) is the step that could add positives, and reading it is Ana's decision.

## Reproduce

    uv run python -m evals.judges.stance_stability
    uv run pytest evals/judges/tests/test_stance_stability.py

Code: `evals/judges/stance_stability.py`. The second command also checks that the committed
JSON is exactly what the verdict files give.
