"""The sample size for a blind test of the stance judge."""

from evals.judges.blind_sample import labels_needed, min_positives
from evals.runners.claude_code import wilson


def test_no_misses_needs_35_positives_for_a_90_percent_lower_bound():
    assert min_positives(0.9, misses=0) == 35
    assert wilson(34, 34)[0] < 0.9 <= wilson(35, 35)[0]


def test_each_miss_raises_the_number_needed():
    one, two = min_positives(0.9, misses=1), min_positives(0.9, misses=2)
    assert 35 < one < two
    assert wilson(one - 1, one)[0] >= 0.9 and wilson(one - 2, one - 1)[0] < 0.9


def test_labels_needed_rounds_up():
    assert labels_needed(35, 38, 467) == 431
    assert labels_needed(35, 37, 109) == 104
