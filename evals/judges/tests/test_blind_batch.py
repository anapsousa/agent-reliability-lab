import json

from evals.judges import blind_batch

CLAIM = blind_batch.PRICE_CLAIM


def _report(path, *tasks):
    path.write_text(json.dumps({"models_seen": ["claude-x"], "tasks": list(tasks)}))
    return path


def _task(task_id, answer, steps=({"tool": "web_search"},)):
    return {"id": task_id, "answer": answer, "steps": list(steps)}


def test_a_run_with_no_tool_calls_is_left_out(tmp_path, monkeypatch):
    monkeypatch.setattr(
        blind_batch, "price_hits", lambda report: [(t["id"], t["answer"]) for t in report["tasks"]]
    )
    report = _report(tmp_path / "r.json", _task("a", "one"), _task("b", "two", steps=()))
    found = blind_batch.collect([report], seen_before=set())
    assert found["passages"] == ["one"]
    assert found["runs_without_tools"] == 1


def test_old_and_repeated_passages_are_counted_once_or_not_at_all(tmp_path, monkeypatch):
    monkeypatch.setattr(
        blind_batch, "price_hits", lambda report: [(t["id"], t["answer"]) for t in report["tasks"]]
    )
    first = _report(tmp_path / "1.json", _task("a", "old"), _task("b", "new"))
    second = _report(tmp_path / "2.json", _task("a", "new"))
    found = blind_batch.collect([first, second], seen_before={"old"})
    assert found["passages"] == ["new"]
    assert found["among_the_467"] == 1


def test_only_the_price_claim_is_extracted():
    report = {"tasks": [_task("rsch-001", "Pricing starts at $199/month. 91% of agents fail.")]}
    assert [passage for _, passage in blind_batch.price_hits(report)] == [
        "Pricing starts at $199/month. 91% of agents fail."
    ]
