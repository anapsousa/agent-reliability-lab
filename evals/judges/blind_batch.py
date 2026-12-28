"""The price-claim passages of a blind batch, counted and fingerprinted. No model calls.

    uv run python -m evals.judges.blind_batch --out <dir outside the repo> REPORT.json ...

Rules: `evals/reports/stance-blind-protocol-2026-12-27.md`. It prints numbers and hashes,
never a passage, so whoever runs it stays unread. The passages go to `--out`, which must
stay out of the public repo until the labels are committed. A task with no tool calls ran
without the fixture web and is left out; name its re-run report alongside the first one.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from evals.fixtures.corpus import load_corpus
from evals.judges.stance_repeats import hits
from evals.tasks.research_agent import load_golden

PRICE_CLAIM = "EvalTools pricing starts at $199/month"
SEEN = Path(__file__).parent / "stance-all-2026-11-27" / "items.jsonl"


def price_hits(report: dict) -> list[tuple[str, str]]:
    """(task id, passage) for every hit on the price claim in one report."""
    golden = {t["id"]: t for t in load_golden()}
    return [
        (task_id, passage)
        for task_id, claim, passage in hits(report, golden, load_corpus().ground_truth)
        if claim == PRICE_CLAIM
    ]


def collect(reports: list[Path], seen_before: set[str]) -> dict:
    found: dict[str, None] = {}
    among, without_tools = set(), 0
    for path in reports:
        report = json.loads(path.read_text(encoding="utf-8"))
        usable = [t for t in report["tasks"] if t["steps"]]
        without_tools += len(report["tasks"]) - len(usable)
        for _, passage in price_hits({**report, "tasks": usable}):
            if passage in seen_before:
                among.add(passage)
            else:
                found[passage] = None
    return {
        "passages": sorted(found),
        "among_the_467": len(among),
        "runs_without_tools": without_tools,
    }


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("reports", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    seen = {json.loads(line)["passage"] for line in SEEN.read_text("utf-8").splitlines()}
    found = collect(args.reports, seen)
    args.out.mkdir(parents=True, exist_ok=True)
    passages = args.out / "price-passages.jsonl"
    if passages.exists():
        raise SystemExit(f"{passages} exists: a batch is extracted once")
    passages.write_text(
        "".join(json.dumps(p, ensure_ascii=False) + "\n" for p in found["passages"]),
        encoding="utf-8",
    )
    manifest = {
        "claim": PRICE_CLAIM,
        "passages": len(found["passages"]),
        "among_the_467_left_out": found["among_the_467"],
        "runs_without_tools_left_out": found["runs_without_tools"],
        "passages_sha256": sha256(passages.read_bytes()),
        "reports_sha256": {p.name: sha256(p.read_bytes()) for p in args.reports},
    }
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
