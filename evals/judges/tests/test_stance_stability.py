"""Run-to-run stability of the stance judge on the 48 labelled passages (no model calls)."""

from __future__ import annotations

import json

import pytest

from evals.judges import stance_stability as ss
from evals.judges.stance import load_labels
from evals.judges.stance_repeats import OUT_DIR as SAMPLE_DIR


def _run(**stances):
    return {item: {"stance": s, "reason": f"why {item}"} for item, s in stances.items()}


def test_stability_counts_flips_and_tells_a_label_flip_from_a_pass_fail_flip():
    labels = {"A": "ASSERTED", "B": "REFUTED", "C": "REFUTED", "D": "REFUTED"}
    runs = {
        "one": _run(A="REFUTED", B="REFUTED", C="REFUTED", D="REFUTED"),
        "two": _run(A="REFUTED", B="UNRELATED", C="NEUTRAL", D="REFUTED"),
        "three": _run(A="REFUTED", B="REFUTED", C="REFUTED", D="REFUTED"),
    }
    got = ss.stability(runs, labels)
    assert got["n"] == 4 and got["unanimous"] == 2
    # B flips between two passing stances; only C crosses the scorer's line.
    assert got["pass_fail_unanimous"] == 3
    assert [(f["item"], f["changes_pass_fail"]) for f in got["flips"]] == [
        ("B", False),
        ("C", True),
    ]
    assert got["pairwise_agreement"] == {"one / two": 2, "one / three": 4, "two / three": 2}


def test_a_majority_vote_cannot_catch_what_every_run_misses():
    labels = {"A": "ASSERTED", "B": "ASSERTED", "C": "REFUTED"}
    runs = {
        "one": _run(A="REFUTED", B="ASSERTED", C="REFUTED"),
        "two": _run(A="REFUTED", B="ASSERTED", C="REFUTED"),
        "three": _run(A="REFUTED", B="UNRELATED", C="REFUTED"),
    }
    got = ss.stability(runs, labels)
    assert got["asserted_positives"] == 2
    assert got["asserted_caught_per_run"] == {"one": 1, "two": 1, "three": 0}
    assert got["asserted_caught_by_majority_vote"] == 1
    assert got["majority_vote_agreement_with_labels"] == 2
    assert got["asserted_passages"][0]["reasons"]["one"] == "why A"


def test_three_different_verdicts_is_no_majority_and_not_a_catch():
    labels = {"A": "ASSERTED"}
    runs = {"one": _run(A="ASSERTED"), "two": _run(A="REFUTED"), "three": _run(A="NEUTRAL")}
    got = ss.stability(runs, labels)
    assert got["no_majority"] == ["A"] and got["asserted_caught_by_majority_vote"] == 0


def test_a_run_missing_a_labelled_passage_raises():
    with pytest.raises(ValueError, match="no verdict"):
        ss.stability({"one": _run(A="REFUTED")}, {"A": "REFUTED", "B": "REFUTED"})


def test_the_three_committed_runs_cover_the_48_and_were_the_same_judge():
    runs = ss.load_runs()
    labels = load_labels(SAMPLE_DIR)
    assert list(runs) == ["24 Nov run 1", "24 Nov run 2", ss.ALL_RUN]
    assert all(set(r) == set(labels) and len(r) == 48 for r in runs.values())
    for _, tag in ss.SAMPLE_RUNS:
        r = json.loads((SAMPLE_DIR / f"judge-{ss.MODEL}-{tag}.json").read_text("utf-8"))
        assert (r["models_used"], r["effort"], r["fresh"]) == ([ss.MODEL], "low", True)


def test_the_committed_stability_file_is_what_the_verdict_files_give():
    """Pins the report's figures: 46 of 48 unanimous, and both assertions missed every time."""
    fresh = {"model": ss.MODEL, **ss.stability(ss.load_runs(), load_labels(SAMPLE_DIR))}
    assert json.loads(ss.out_file().read_text("utf-8")) == fresh
    assert (fresh["unanimous"], fresh["pass_fail_unanimous"]) == (46, 48)
    assert fresh["asserted_positives"] == 2
    assert set(fresh["asserted_caught_per_run"].values()) == {0}
    assert fresh["asserted_caught_by_majority_vote"] == 0
    assert all(not f["changes_pass_fail"] and f["label"] == "REFUTED" for f in fresh["flips"])
