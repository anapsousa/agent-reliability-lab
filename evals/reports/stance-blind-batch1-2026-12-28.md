# Blind test of the stance judge: batch 1 generated, nothing read, nothing judged

28 December 2026. Rules: `stance-blind-protocol-2026-12-27.md`, committed before these runs.

**Batch 1 holds 34 passages on the price claim.** The protocol expects to need about 104 (for
35 assertions), so expect about three batches. No passage was opened, no label exists, and
the judge has not run.

| Model (alias) | Resolved to | Price passages |
|---|---|---|
| haiku | claude-haiku-5-5 | 6 |
| sonnet | claude-sonnet-5-6 | 12 |
| opus | claude-opus-5-6 | 16 |

One run of the whole golden set (40 tasks) per model, Claude Code 2.1.357, on the
subscription. Agent, golden set, fixtures and scorers are identical to `992aa14`. The 467
were written by the 5-5 versions of all three: sonnet and opus here are newer (5-6), haiku
is the same id. None of the 34 passages is among the 467.

## The runner fault this turned up

Three of the 40 haiku tasks (rsch-007, 008, 009) ran **with no web at all**. The fixture
server had not connected (`status: failed` in the run's first event), Claude Code answered
anyway, and the runner accepted an empty tool list: it only rejected a wrong one. All three
were scored as ordinary runs. The likely cause is Claude Code's 30-second start limit on a
busy disk; that is an inference from the timings, not something a log of those runs shows.

Fixed: the runner now allows 120 seconds, makes up to three attempts when the server is
missing, records `startup_retries`, and stops if it never connects. No run after the fix
needed a retry. The 12 committed reports from September to November have no run without a
tool call, so published figures are unaffected.

## Where this departs from the protocol

The protocol takes every price passage of every batch. It did not foresee a run without the
web, which is not the agent under test. So the three haiku tasks were run again once and the
new runs used; **one price passage in the three discarded answers is left out**. The choice
was made on a mechanical fact (no tool call), before any passage was read, but after the
runner had printed each task's pass/fail marks. The haiku run used the old runner; its three
re-runs, sonnet and opus used the fixed one, which changes only how startup is handled.

## Where the passages are

Not in this repo: a reader must not find them before labelling, and the answers can quote
private context. `evals/judges/stance-blind-2026-12-28/manifest.json` holds the SHA-256 of
the passage file and of the four run reports, so they can be checked when published. The
passage file exists in one copy, on the owner's machine.

While finding the fault, five one-line probes ("Say OK.") were sent to haiku to test the
server's start. None used a golden-set task.

```bash
python -m evals.judges.blind_batch --out <dir outside the repo> <the four run reports>
```

## Next

The owner names a reader who is not them, in a commit, before anyone opens a passage
(rule 5). Batches 2 and 3 can then follow under rule 8.

## Limits

One claim, one fictional company, one agent. The 34 are not a result of any kind.
