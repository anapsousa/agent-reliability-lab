"""How big a blind sample of the stance judge has to be, worked out before it is drawn.

    uv run python -m evals.judges.blind_sample

No model calls. The protocol it serves is `evals/reports/stance-blind-protocol-2026-12-27.md`.
"""

from __future__ import annotations

from evals.runners.claude_code import wilson


def min_positives(bar: float = 0.9, misses: int = 0) -> int:
    """Fewest human ASSERTED passages at which the 95% Wilson lower bound reaches `bar`."""
    n = misses + 1
    while wilson(n - misses, n)[0] < bar:
        n += 1
    return n


def labels_needed(positives: int, seen: int, of: int) -> int:
    """Passages to label to expect `positives`, at a rate of `seen` in `of` (rounded up)."""
    return -(-positives * of // seen)


if __name__ == "__main__":
    # Rates are the unqualified v2 judge's counts, `stance-all-rubric-v2/summary.json`.
    for misses in (0, 1, 2):
        n = min_positives(misses=misses)
        print(
            f"misses={misses}: {n} positives, about {labels_needed(n, 38, 467)} labels "
            f"over all claims or {labels_needed(n, 37, 109)} on the price claim"
        )
