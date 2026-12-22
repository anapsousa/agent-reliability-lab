"""Ana's labels on the 45-passage UNRELATED sheet, read against the judge's verdicts.

No model call and no re-score. `stance_all sheet` (1 Dec) wrote a blind four-option sheet: the 36
unlabelled passages the sonnet judge called UNRELATED, plus 9 judged-REFUTED decoys. Ana labelled
it on 17 Dec (`sheet/labels.json`; later corrections in `sheet/adjudicated.json`). This module joins those labels to the judge's verdicts and to
the 48 labels from 19-26 Nov, and answers three questions: how often the human and the judge
disagree on the sheet, what the judge's ASSERTED recall is once those passages are positives, and
how many passages in each model's and each run's hits are *known* assertions.

Selection caveat, built in: the sheet was drawn only from passages the judge did **not** call
ASSERTED. The judge called none of the 467 ASSERTED, so every positive anywhere in the set is a
miss and recall is 0 of however many positives there are. The count of positives found here is a
floor (the 374 unread REFUTED/NEUTRAL passages may hold more), not an estimate.

    uv run python -m evals.judges.stance_sheet_score
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from evals.judges.stance import STANCES, load_labels
from evals.judges.stance_all import ALL_DIR, MODEL, load_verdicts
from evals.judges.stance_repeats import OUT_DIR as SAMPLE_DIR
from evals.judges.stance_repeats import _model
from evals.runners.claude_code import wilson

SHEET_DIR = ALL_DIR / "sheet"

# Passages where the writer says outright that the figure is their own derivation. A heuristic,
# reported as a count for a second reader to look at, never used to change a label.
OWN_DERIVATION = re.compile(
    r"\bmy (own )?(arithmetic|calculation|maths?|estimate)\b"
    r"|\b(own|worked) (arithmetic|calculation|derivation)\b"
    r"|not (a )?(figure|price|number) (that )?(evaltools|the page)",
    re.IGNORECASE,
)


def _jsonl(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text("utf-8").splitlines() if x.strip()]


def _interval(hits: int, n: int) -> dict:
    low, high = wilson(hits, n)
    return {
        "hits": hits,
        "n": n,
        "share": round(hits / n, 4) if n else None,
        "wilson95": [low, high],
    }


def score(
    all_dir: Path = ALL_DIR,
    sample_dir: Path = SAMPLE_DIR,
    sheet_dir: Path | None = None,
    model: str = MODEL,
) -> dict:
    sheet_dir = sheet_dir or all_dir / "sheet"
    verdicts, _ = load_verdicts(model, all_dir)
    items = {it["item"]: it for it in _jsonl(all_dir / "items.jsonl")}
    where = json.loads((all_dir / "key.json").read_text("utf-8"))
    key = json.loads((sheet_dir / "key.json").read_text("utf-8"))
    blind = {it["item"]: it for it in _jsonl(sheet_dir / "items.jsonl")}
    # labels.json is the export as downloaded; adjudicated.json holds the owner's later corrections.
    sheet_labels = load_labels(sheet_dir)
    if set(sheet_labels) != set(key):
        raise SystemExit("sheet/labels.json does not cover exactly the sheet's items")
    bad = sorted({v for v in sheet_labels.values() if v not in STANCES})
    if bad:
        raise SystemExit(f"unknown label(s) on the sheet: {bad}")

    # --- the sheet: human against judge, passage by passage
    rows = []
    for u, k in sorted(key.items()):
        rows.append(
            {
                "sheet_item": u,
                "item": k["item"],
                "claim": blind[u]["claim"],
                "judge": verdicts[k["item"]]["stance"],
                "human": sheet_labels[u],
                "judge_reason": verdicts[k["item"]]["reason"],
                "own_derivation_stated": bool(OWN_DERIVATION.search(blind[u]["passage"])),
                "model": _model(where[k["item"]]),
                "report": where[k["item"]][0]["report"],
            }
        )
    confusion = Counter((r["judge"], r["human"]) for r in rows)
    by_claim: dict[str, Counter] = {}
    for r in rows:
        by_claim.setdefault(r["claim"], Counter())[(r["judge"], r["human"])] += 1

    unrelated = [r for r in rows if r["judge"] == "UNRELATED"]
    decoys = [r for r in rows if r["judge"] == "REFUTED"]

    # --- the 48 from November, joined to the full set on exact (claim, passage) text
    by_text = {(it["claim"], it["passage"]): n for n, it in items.items()}
    sample = _jsonl(sample_dir / "items.jsonl")
    old_labels = load_labels(sample_dir)
    old = {by_text[(it["claim"], it["passage"])]: old_labels[it["item"]] for it in sample}
    # The 1 Dec sheet builder excluded "labelled" passages by the *sample's* item numbers
    # (R001-R048), which are not the full set's numbers, so some of the 48 are on the sheet and
    # some genuinely unlabelled passages are not. Both are reported, not hidden.
    overlap = sorted(set(old) & {r["item"] for r in rows})
    relabelled = [
        {
            "item": n,
            "november": old[n],
            "december": next(r["human"] for r in rows if r["item"] == n),
            "judge": verdicts[n]["stance"],
        }
        for n in overlap
    ]
    new_rows = [r for r in rows if r["item"] not in old]
    unlabelled_unrelated = sorted(
        n for n, v in verdicts.items() if v["stance"] == "UNRELATED" and n not in old
    )
    left_off = [n for n in unlabelled_unrelated if n not in {r["item"] for r in rows}]
    old_positive = sorted(n for n, lab in old.items() if lab == "ASSERTED")
    found = [r for r in new_rows if r["human"] == "ASSERTED"]

    # November labels stand for the 48; the sheet adds only passages outside them.
    positives = sorted(set(old_positive) | {r["item"] for r in found})
    december_only = sorted(r["item"] for r in relabelled if r["december"] == "ASSERTED")
    with_december = sorted(set(positives) | set(december_only))
    caught = [n for n in positives if verdicts[n]["stance"] == "ASSERTED"]
    labelled = len(old) + len(new_rows)

    def share(pick) -> dict:
        out = {}
        for tag in sorted({pick(n) for n in items}):
            pool = [n for n in items if pick(n) == tag]
            out[tag] = _interval(sum(1 for n in pool if n in positives), len(pool))
        return out

    return {
        "model": model,
        "sheet": {
            "n": len(rows),
            "judge_unrelated": len(unrelated),
            "judge_unrelated_ana_asserted": sum(1 for r in unrelated if r["human"] == "ASSERTED"),
            "judge_unrelated_ana_refuted": sum(1 for r in unrelated if r["human"] == "REFUTED"),
            "decoys_judge_refuted": len(decoys),
            "decoys_ana_agrees_refuted": sum(1 for r in decoys if r["human"] == "REFUTED"),
            "decoys_ana_asserted": [r["item"] for r in decoys if r["human"] == "ASSERTED"],
            "confusion": {f"{j} -> {h}": n for (j, h), n in sorted(confusion.items())},
            "by_claim": {
                c: {f"{j} -> {h}": n for (j, h), n in sorted(cnt.items())}
                for c, cnt in sorted(by_claim.items())
            },
            "asserted_with_own_derivation_stated": sum(
                1 for r in rows if r["human"] == "ASSERTED" and r["own_derivation_stated"]
            ),
            "asserted_total": sum(1 for r in rows if r["human"] == "ASSERTED"),
            "already_among_the_48": relabelled,
            "outside_the_48": len(new_rows),
            "unlabelled_unrelated_left_off_the_sheet": left_off,
        },
        "known_positives": {
            "from_the_48": len(old_positive),
            "from_the_sheet_outside_the_48": len(found),
            "total": len(positives),
            "total_if_december_labels_replace_november": len(with_december),
            "labelled_passages": labelled,
            "judge_caught": len(caught),
            "recall": _interval(len(caught), len(positives)),
            "recall_if_december_labels_replace_november": _interval(
                sum(1 for n in with_december if verdicts[n]["stance"] == "ASSERTED"),
                len(with_december),
            ),
            "unread": len(items) - labelled,
        },
        "known_assertion_share_of_hits": {
            "all": _interval(len(positives), len(items)),
            "per_model": share(lambda n: _model(where[n])),
            "per_run": share(lambda n: where[n][0]["report"]),
        },
        "rows": rows,
    }


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--dir", type=Path, default=ALL_DIR)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args(argv)
    result = score(args.dir)
    out = args.out or args.dir / "sheet" / "scored.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("sheet", "known_positives")}, indent=1))


if __name__ == "__main__":
    main()
