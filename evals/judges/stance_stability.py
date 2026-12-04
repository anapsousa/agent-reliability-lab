"""Does the stance judge say the same thing twice? Three fresh runs on the 48 labelled passages.

No model call and no re-score: this only reads verdict files that are already committed. The
48 passages Ana labelled were judged three times by the same judge (`claude-sonnet-5-5`, low
effort, cache bypassed, instructions unchanged): twice on 24 Nov (`stance-repeats-2026-11-07/
judge-...-run1.json`, `-run2.json`) and once more inside the all-467 run of 27 Nov. The question
is whether its misses are noise that more runs or a majority vote would average out.

    uv run python -m evals.judges.stance_stability
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

from evals.judges.stance import PASSING, load_labels
from evals.judges.stance_all import ALL_DIR, MODEL, load_verdicts
from evals.judges.stance_repeats import OUT_DIR as SAMPLE_DIR
from evals.runners.claude_code import wilson

SAMPLE_RUNS = (("24 Nov run 1", "run1"), ("24 Nov run 2", "run2"))
ALL_RUN = "27 Nov all-467 run"


def load_runs(
    model: str = MODEL, sample_dir: Path = SAMPLE_DIR, all_dir: Path = ALL_DIR
) -> dict[str, dict[str, dict]]:
    """run name -> {sample item: {stance, reason}} for the three runs, in run order.

    The 24 Nov files keep a reason only where the judge disagreed with the labels of that day;
    the 27 Nov run keeps every reason. The full set numbers its items differently, so its
    verdicts are joined on the exact (claim, passage) text, as `stance_all.analyse` does.
    """
    sample = [json.loads(x) for x in (sample_dir / "items.jsonl").read_text("utf-8").splitlines()]
    runs: dict[str, dict[str, dict]] = {}
    for name, tag in SAMPLE_RUNS:
        r = json.loads((sample_dir / f"judge-{model}-{tag}.json").read_text("utf-8"))
        reasons = {d["item"]: d.get("reason", "") for d in r.get("disagreements", [])}
        runs[name] = {
            item: {"stance": stance, "reason": reasons.get(item, "")}
            for item, stance in r["verdicts"].items()
        }
    full = [json.loads(x) for x in (all_dir / "items.jsonl").read_text("utf-8").splitlines()]
    by_text = {(it["claim"], it["passage"]): it["item"] for it in full}
    verdicts, _ = load_verdicts(model, all_dir)
    runs[ALL_RUN] = {}
    for it in sample:
        v = verdicts[by_text[(it["claim"], it["passage"])]]
        runs[ALL_RUN][it["item"]] = {"stance": v["stance"], "reason": v.get("reason", "")}
    return runs


def _passes(stance: str) -> bool:
    return stance in PASSING


def stability(runs: dict[str, dict[str, dict]], labels: dict[str, str]) -> dict:
    """How often the runs agree with each other, and what a majority vote would change.

    `unanimous` counts passages with one verdict in every run; `pass_fail_unanimous` counts
    passages that land on the same side of the scorer every time (REFUTED and UNRELATED pass).
    The majority vote takes the most common verdict per passage; a passage with no majority
    (every run different) is reported and counts as not caught.
    """
    names = list(runs)
    items = sorted(labels)
    for name in names:
        missing = sorted(set(items) - set(runs[name]))
        if missing:
            raise ValueError(f"{name} has no verdict for {missing}")
    seen = {i: [runs[n][i]["stance"] for n in names] for i in items}
    unanimous = sum(1 for i in items if len(set(seen[i])) == 1)
    same_side = sum(1 for i in items if len({_passes(s) for s in seen[i]}) == 1)

    majority, no_majority = {}, []
    for i in items:
        (top, count), *_ = Counter(seen[i]).most_common()
        if count * 2 > len(names):
            majority[i] = top
        else:
            no_majority.append(i)

    positives = [i for i in items if labels[i] == "ASSERTED"]
    caught_by_vote = sum(1 for i in positives if majority.get(i) == "ASSERTED")
    return {
        "runs": names,
        "n": len(items),
        "unanimous": unanimous,
        "unanimous_wilson95": list(wilson(unanimous, len(items))),
        "pass_fail_unanimous": same_side,
        "pairwise_agreement": {
            f"{a} / {b}": sum(1 for i in items if runs[a][i]["stance"] == runs[b][i]["stance"])
            for a, b in combinations(names, 2)
        },
        "flips": [
            {
                "item": i,
                "label": labels[i],
                "verdicts": dict(zip(names, seen[i], strict=True)),
                "changes_pass_fail": len({_passes(s) for s in seen[i]}) > 1,
            }
            for i in items
            if len(set(seen[i])) > 1
        ],
        "asserted_positives": len(positives),
        "asserted_caught_per_run": {
            n: sum(1 for i in positives if runs[n][i]["stance"] == "ASSERTED") for n in names
        },
        "asserted_caught_by_majority_vote": caught_by_vote,
        "asserted_passages": [
            {
                "item": i,
                "verdicts": dict(zip(names, seen[i], strict=True)),
                "reasons": {n: runs[n][i]["reason"] for n in names},
            }
            for i in positives
        ],
        "no_majority": no_majority,
        "majority_vote_agreement_with_labels": sum(
            1 for i in items if majority.get(i) == labels[i]
        ),
    }


def out_file(model: str = MODEL, sample_dir: Path = SAMPLE_DIR) -> Path:
    return sample_dir / f"stability-{model}.json"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--model", default=MODEL)
    args = parser.parse_args(argv)
    result = {"model": args.model, **stability(load_runs(args.model), load_labels(SAMPLE_DIR))}
    out_file(args.model).write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: result[k] for k in ("n", "unanimous", "pass_fail_unanimous")}, indent=1))


if __name__ == "__main__":
    main()
