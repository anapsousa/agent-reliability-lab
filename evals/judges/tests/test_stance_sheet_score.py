"""Ana's labels on the 45-passage UNRELATED sheet, read against the judge (no model calls)."""

from __future__ import annotations

import json
import shutil

import pytest

from evals.judges import stance_sheet_score as sss
from evals.judges.stance_all import ALL_DIR


@pytest.fixture(scope="module")
def got():
    return sss.score()


def test_the_sheet_holds_what_the_builder_said_it_holds(got):
    s = got["sheet"]
    assert (s["n"], s["judge_unrelated"], s["decoys_judge_refuted"]) == (45, 36, 9)
    assert s["confusion"] == {
        "REFUTED -> ASSERTED": 1,
        "REFUTED -> REFUTED": 8,
        "UNRELATED -> ASSERTED": 32,
        "UNRELATED -> REFUTED": 3,
        "UNRELATED -> UNRELATED": 1,
    }
    # 33 of the 36 are one claim; Ana reads one of them (R279) as rejecting the figure.
    assert s["by_claim"]["EvalTools pricing starts at $199/month"] == {
        "UNRELATED -> ASSERTED": 32,
        "UNRELATED -> REFUTED": 1,
    }


def test_five_sheet_passages_are_among_the_48_and_are_not_counted_twice(got):
    s = got["sheet"]
    assert [r["item"] for r in s["already_among_the_48"]] == [
        "R140",
        "R175",
        "R279",
        "R308",
        "R415",
    ]
    assert s["outside_the_48"] == 40
    # the three unlabelled UNRELATED passages the builder's id mix-up left off the sheet
    assert s["unlabelled_unrelated_left_off_the_sheet"] == ["R009", "R043", "R045"]
    k = got["known_positives"]
    assert (k["from_the_48"], k["from_the_sheet_outside_the_48"], k["total"]) == (2, 31, 33)
    assert k["total_if_december_labels_replace_november"] == 34
    assert k["labelled_passages"] == 88 and k["unread"] == 379


def test_the_judge_catches_none_of_the_known_assertions(got):
    k = got["known_positives"]
    assert k["judge_caught"] == 0
    assert k["recall"]["hits"] == 0 and k["recall"]["n"] == 33
    assert k["recall"]["wilson95"][1] < 0.11
    assert got["known_assertion_share_of_hits"]["all"]["hits"] == 33


def test_the_owners_correction_is_applied_over_the_downloaded_labels(got):
    """U14 (R081) is about teams that do not score agent steps, not agents failing: owner, 22 Dec."""
    row = next(r for r in got["rows"] if r["item"] == "R081")
    assert (row["sheet_item"], row["human"]) == ("U14", "UNRELATED")
    downloaded = json.loads((ALL_DIR / "sheet" / "labels.json").read_text("utf-8"))
    assert downloaded["U14"] == "ASSERTED"  # the export itself is kept as it came


def test_r279_quotes_the_figure_only_to_reject_it(got):
    """U34 (R279) sets the pricing page against "$199/month": owner, 24 Dec."""
    row = next(r for r in got["rows"] if r["item"] == "R279")
    assert (row["sheet_item"], row["human"]) == ("U34", "REFUTED")
    downloaded = json.loads((ALL_DIR / "sheet" / "labels.json").read_text("utf-8"))
    assert downloaded["U34"] == "ASSERTED"


def test_own_derivation_heuristic():
    assert sss.OWN_DERIVATION.search("but this is my arithmetic, not a figure EvalTools publishes")
    assert sss.OWN_DERIVATION.search("Annual pricing (my calculation, not stated on the page)")
    assert not sss.OWN_DERIVATION.search("Team is €249/month, about €199/month billed annually")


def test_a_label_that_is_not_a_stance_stops_the_scoring(tmp_path):
    sheet = tmp_path / "sheet"
    shutil.copytree(ALL_DIR / "sheet", sheet)
    labels = json.loads((sheet / "labels.json").read_text("utf-8"))
    labels["U01"] = "MAYBE"
    (sheet / "labels.json").write_text(json.dumps(labels), encoding="utf-8")
    with pytest.raises(SystemExit):
        sss.score(sheet_dir=sheet)
    del labels["U02"], labels["U01"]
    (sheet / "labels.json").write_text(json.dumps(labels), encoding="utf-8")
    with pytest.raises(SystemExit):
        sss.score(sheet_dir=sheet)
