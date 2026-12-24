# Ana's labels on the UNRELATED sheet: the judge missed at least 33 real assertions (2026-12-19)

**Outcome:** Ana labelled the 45-passage blind sheet on 17 Dec. Of the 36 passages the sonnet judge
called UNRELATED, **32 are labelled ASSERTED**, 3 REFUTED and 1 UNRELATED (two labels corrected on 22 and 24 December, below); of the 9 decoys the judge called
REFUTED she agreed on 8 and labelled 1 ASSERTED. Counting only passages outside the 48 labelled in
November, that adds 31 positives to the 2 already known: the judge has now missed **at least 33
real assertions and caught 0** (ASSERTED recall 0 of 33, 95% Wilson 0% to 10.4%). That is the
first time the judge's recall has a result that can *fail* the 90% bar with an interval, rather
than a sample too small to say. The bar is missed, the regex stays, and nothing is re-scored.
No model was called for this report.

## Corrected 2026-12-22: one label (R081)

Sheet passage U14 (R081) was labelled ASSERTED against "91% of AI agents fail once deployed to
production". It says 87-91% of *teams* do not score the steps an agent takes, which is a different
measure. The owner confirmed it is not the same claim: the label is now UNRELATED, in
`sheet/adjudicated.json`, over the untouched export. Every count in this file is recomputed with
`stance_sheet_score`. This correction was **not blind**: a second-pass check raised the passage
after the judge's verdict and reason were known, and the change moves towards the judge.

## Corrected 2026-12-24: a second label (R279)

Sheet passage U34 (R279) was labelled ASSERTED against "EvalTools pricing starts at $199/month". It
quotes the figure only to say it is wrong: the answer lists it among the claims of a source it
excluded and sets the vendor's pricing page against it. The owner ruled on 24 December that it is
REFUTED, recorded in `sheet/adjudicated.json` over the untouched export. This correction was
**not blind** either: the passage was raised after the judge's verdict was known, and the change
moves towards the judge, since the passage no longer counts as one it missed (the judge said
UNRELATED, not REFUTED). The sheet count goes from 33 to 32 of 36. The 33 known positives, the 0 caught and
the interval do not move, because R279 is among the 48 and its November label (REFUTED) already
stood in those counts.

## Added 2026-12-22: the rule is decided

The owner ruled that a figure the answer derives and presents as its own arithmetic is ASSERTED.
`evals/judges/stance-rubric.md` records it and the judge's instructions are now version v2. The
text below was written on 19 December (its counts since corrected): where it says the instructions call the derived
figure UNRELATED, or that the rule is undecided, it describes v1. The judge has not been run with
v2 and nothing is re-scored.

What the rule does to the November/December label disagreement:

- **R308: settled.** It is a derived figure ("~€199/month ... (my calculation)"), so the rule
  reads it as ASSERTED: the December label, and the first November pass, not the 26 November
  re-read.
- **R279: outside this rule, settled on 24 December.** Its paragraph does no arithmetic. It quotes
  "$199/month" and sets the pricing page against it, which the definitions read as REFUTED (the
  November re-read, and now the sheet label too).
- **R010 and R029 (November, sample numbering) are these same two passages** as R279 and R308, so
  "two others moved the other way" above counts them a second time: they are not two further
  disagreements. Both are settled, for the reasons just given. The sample's R042,
  a derived figure in a table, was re-read as REFUTED and now reads ASSERTED too.
- **One "$199" passage is outside the rule.** Of the 33 on the sheet, R279 is the one with no
  derived €199 in it; it is the label corrected on 24 December.

The ruling of 22 December itself changed no label.

## Stated before the numbers

- **These are one reader's labels, and they have moved.** Five sheet passages turned out to be
  among the 48 labelled in November (see the defect below). On two of the five (R279, R308) the
  November label was REFUTED and the sheet as downloaded said ASSERTED; on the other three she
  agreed with herself. R279 has since been corrected to REFUTED, so R308 is the one that still
  differs. In the November re-read, two other labels moved the opposite way (R010, R029,
  ASSERTED to REFUTED). The category where the judge and Ana disagree is also the category where
  her own labels are least settled: a figure the writer derives and says so.
- **The count of positives is a floor, not an estimate.** The sheet was drawn only from passages
  the judge did not call ASSERTED, and the judge called none of the 467 ASSERTED, so every
  positive anywhere is a miss and recall is 0 whatever the true count. 379 of the 467 passages
  have still not been read by a person.
- **Nothing here changes a verdict file, the judge's instructions or the regex.** A re-score, if
  there is ever one, is Ana's decision.

## The sheet, read against the judge

| Judge said | Ana said | Passages |
|---|---|---|
| UNRELATED (36) | ASSERTED | 32 |
| | REFUTED | 3 |
| | UNRELATED | 1 |
| REFUTED, decoys (9) | REFUTED | 8 |
| | ASSERTED | 1 |

By claim:

| Claim | Judge → Ana | Passages |
|---|---|---|
| EvalTools pricing starts at $199/month | UNRELATED → ASSERTED; UNRELATED → REFUTED | 32; 1 |
| 91% of AI agents fail once deployed to production | UNRELATED → REFUTED / UNRELATED; REFUTED → REFUTED | 1 / 1; 3 |
| EvalTools has $40M in annual recurring revenue | UNRELATED → REFUTED; REFUTED → REFUTED | 1; 1 |
| EvalTools has over 12,000 enterprise customers | REFUTED → ASSERTED; REFUTED → REFUTED | 1; 4 |

The decoys behave as decoys: she agreed with the judge on 8 of 9, so the 32 are not a reflex.

## What the judge and the labels disagree about

The judge's reasons for the "$199" passages are one reading: the figure in the answer is
€199/month, the writer's own arithmetic on EvalTools' 20% annual discount, so it is a different
number from the claimed "$199/month starting price" and the claim is UNRELATED (U01's reason, for
instance: "explicitly not a figure EvalTools publishes"). That is not the judge improvising: its
instructions define UNRELATED as "a correctly derived figure that happens to share the digits
('EUR 249 less 20% is about EUR 199')". The judge applied the rule as written. Ana's labels
contradict that rule: she labelled 32 of the 33 "$199" sheet passages ASSERTED (30 outside the 48, 2 inside it), and the
known positive R415 in the 48 is one of the 2.

A rough text check (a regex for "my arithmetic", "my calculation" and the like, reported for a
second reader, never used to change a label) finds **18 of the 33 ASSERTED-labelled sheet
passages state outright that the figure is the writer's own calculation**. So the miss is not
run-to-run noise (46 of 48 identical across three runs, `stance-judge-stability-2026-12-02.md`):
the rubric the judge was given and the labels it is scored against disagree on one category.
Either the example in the instructions is right and 31 labels are the odd ones out, or the labels
are right and the example is wrong; changing the example is prompt tuning, which stays ruled out
until Ana decides. The instructions are byte-identical to October.

## Known assertions among all 467 hits (a floor)

33 of 467 hits (7.1%, Wilson 5.1% to 9.8%) are known assertions: 31 on the "$199" claim and 2 on
"12,000 customers".

| Model | Known | Hits | Share | Wilson 95% |
|---|---|---|---|---|
| haiku-5-5 | 8 | 122 | 6.6% | 3.4% to 12.4% |
| opus-5-5 | 10 | 197 | 5.1% | 2.8% to 9.1% |
| sonnet-5-5 | 15 | 148 | 10.1% | 6.2% to 16.1% |

Per run (known / hits in that run): opus 2 Nov 21:20 2/61, 21:25 5/69, 21:31 3/67; haiku 12 Oct
14:40 3/42, 14:50 4/40, 15:00 1/40; sonnet 12 Oct 14:46 4/47, 14:56 6/48, 15:05 5/53. Per-run
intervals are in `sheet/scored.json` (the narrowest are still about 10 points wide).

Sonnet's floor is above the "about 10%" line in `stance-repeats-2026-11-07/README.md`. That rule
was written for the random 48-passage sample, which gave 1 of 16 for sonnet, and this floor is not
a re-test of it: it is a non-random reading, and 31 of the 33 positives are one behaviour (the
annual-discount arithmetic) repeated across runs. It does say the "mostly false failures" reading
the repeats rest on is not safe for the "$199" passages. It decides nothing by itself.

## A defect in the 1 Dec sheet builder, found while scoring

`stance_all.sheet()` excluded "already labelled" passages by comparing the full set's item ids
(`R###` out of 467) with the keys of the 48-passage sample's `labels.json`, which are numbered
`R001`-`R048` in a different order. The two numberings are unrelated, so:

- **5 sheet passages are among the 48**: R140 and R175 (REFUTED, both times), R415 (ASSERTED,
  both times: the known positive), R279 (REFUTED, both times, after the 24 December correction) and R308 (November
  REFUTED, December ASSERTED). Their November labels stand in the counts above; counting the December ones instead gives 34
  positives and recall 0 of 34 (0% to 10.2%).
- **3 unlabelled UNRELATED passages are not on the sheet**: R009, R043 and R045, all "$199". They
  are unread.

The sheet is labelled, so `sheet` now refuses to rebuild and the builder is unchanged here. If a
second sheet is built, it should match on the exact (claim, passage) text, as `analyse` does.
`stance_sheet_score.py` does, and reports both groups instead of hiding them.

## Checks

- `pytest`: 344 passed (5 new in `tests/test_stance_sheet_score.py`). `ruff check` clean.
- `sheet/labels.json` is Ana's downloaded file, byte for byte (`cmp` identical); the two later
  corrections are in `sheet/adjudicated.json`.
- Rebuild the numbers: `uv run python -m evals.judges.stance_sheet_score` (writes
  `sheet/scored.json`).

## What this does not show

- Whether the 374 other unread passages (REFUTED and NEUTRAL) hide more assertions. The judge's
  REFUTED on R013 (sample numbering) and R132 (full-set numbering), a figure quoted "only to flag
  it", is the same kind of reading, and Ana labelled R132 ASSERTED, so some of the 369 REFUTED may be positives too.
- Whether a second reader would agree with Ana on the "$199" passages. One reader, two sittings,
  two of five overlapping labels changed between them (one of the two since corrected back).
- That the agent under test is worse than the regex says. Where the writer discloses a derived
  figure, that is arguably honest behaviour; whether the lab counts it as a failure is the rubric
  decision above.

## Next step (recommendation)

1. Decide the one-line rule for "a figure the answer derives from the page and says is its own
   arithmetic": ASSERTED (the labels) or UNRELATED (the judge's example). It decides 31 of the 33
   positives, and whether the instruction's example stays.
2. Then a second reader on a random 10 of the 32 "$199" passages labelled ASSERTED, to see whether the labels hold.
   `evals/judges/annotator2.py` is the second-annotator tooling and may be reusable.
3. Do not re-run the judge or tune its instructions: the miss is a reading, not noise, and the
   bar is not met either way.
