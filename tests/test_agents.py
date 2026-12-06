from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from exohunter.agents import llm, tools, verifier
from tests.synth import seeded_db, thresholds

MID = "M-EH-000001-transit_fit-Rp_rearth"


def test_tools_read_db(tmp_path: Path) -> None:
    con: Any = seeded_db(tmp_path / "t.duckdb")
    cand = tools.get_candidate(con, "EH-000001")
    assert cand["gaia_dr4_id"] == 101 and cand["score_available"] is True
    assert cand["verdict"][0]["final_status"] == "candidat_robuste"
    metrics = json.loads(
        tools.call(con, "list_metrics", {"cand_id": "EH-000001", "module": "characterize"})
    )
    assert {m["metric_id"] for m in metrics} == {MID, "M-EH-000001-transit_fit-verdict"}
    assert tools.get_score(con, "EH-000001")["cite_as"] == "{{score:EH-000001}}"
    assert tools.get_candidate(con, "EH-9")["error"].startswith("candidat inconnu")
    with pytest.raises(KeyError):
        tools.call(con, "drop_table", {})


def test_verifier_rejects_any_written_number(tmp_path: Path) -> None:
    con: Any = seeded_db(tmp_path / "t.duckdb")
    ok = f"Le candidat EH-000001 (TIC 12345, Gaia DR4) a un rayon de {{{{metric:{MID}}}}}."
    assert verifier.check(ok, [MID], ["EH-000001"]).ok
    bad = "Le rayon vaut 2,3 rayons terrestres."
    res = verifier.check(bad, [MID])
    assert not res.ok and "2,3" in res.problems[0]
    unknown = verifier.check("{{metric:M-EH-000001-x-y}}", [MID])
    assert not unknown.ok and "inconnue" in unknown.problems[0]
    rendered = verifier.render(ok + " Score {{score:EH-000001}}.", con)
    assert "2.31 (−0.1 / +0.12) Rearth" in rendered and "0.82 (intervalle 0.75–0.88)" in rendered
    assert "pass" in verifier.render("{{metric:M-EH-000001-odd_even-verdict}}", con)


class FakeClient:
    """Simule client.beta.messages.create : un appel d'outil puis une réponse texte."""

    def __init__(self, replies: list[SimpleNamespace]) -> None:
        self.replies = replies
        self.calls: list[dict[str, Any]] = []
        self.beta = SimpleNamespace(messages=SimpleNamespace(create=self.create))

    def create(self, **kw: Any) -> SimpleNamespace:
        self.calls.append(kw)
        return self.replies.pop(0)


def _reply(stop: str, content: list[dict[str, Any]], tokens: int = 100) -> SimpleNamespace:
    return SimpleNamespace(
        stop_reason=stop, content=content, usage=SimpleNamespace(output_tokens=tokens)
    )


def test_agent_loop_runs_tools_and_logs(tmp_path: Path) -> None:
    con: Any = seeded_db(tmp_path / "t.duckdb")
    client = FakeClient(
        [
            _reply(
                "tool_use",
                [
                    {
                        "type": "tool_use",
                        "id": "tu1",
                        "name": "list_metrics",
                        "input": {"cand_id": "EH-000001"},
                    }
                ],
            ),
            _reply("end_turn", [{"type": "text", "text": f"Rayon : {{{{metric:{MID}}}}}."}]),
        ]
    )
    th = thresholds("agents")
    res = llm.write_summary(client, con, "EH-000001", th)
    assert res.tool_calls == 1 and res.text.endswith(".")
    first = client.calls[0]
    assert first["model"] == "claude-opus-5-5"
    assert first["thinking"] == {"type": "adaptive"}
    assert first["fallbacks"] == "default" and first["betas"] == [llm.FALLBACK_BETA]
    # La liste des messages est partagée : on cherche le tour « user » qui porte le résultat.
    msgs = client.calls[1]["messages"]
    tool_result = next(m for m in msgs if m["role"] == "user" and isinstance(m["content"], list))[
        "content"
    ][0]
    assert tool_result["tool_use_id"] == "tu1" and MID in tool_result["content"]
    n_log = con.execute("SELECT count(*) FROM agent_log WHERE cand_id = 'EH-000001'").fetchone()[0]
    assert n_log == 3  # deux requêtes + un appel d'outil


def test_agent_stops_on_refusal_and_budget(tmp_path: Path) -> None:
    con: Any = seeded_db(tmp_path / "t.duckdb")
    th = thresholds("agents")
    with pytest.raises(llm.AgentError, match="refus"):
        llm.write_summary(FakeClient([_reply("refusal", [])]), con, "EH-000001", th)
    with pytest.raises(llm.AgentError, match="budget"):
        llm.write_summary(FakeClient([_reply("end_turn", [], tokens=10**6)]), con, "EH-000001", th)
    loop = [
        _reply(
            "tool_use",
            [
                {
                    "type": "tool_use",
                    "id": f"t{i}",
                    "name": "get_score",
                    "input": {"cand_id": "EH-000001"},
                }
            ],
            1,
        )
        for i in range(20)
    ]
    with pytest.raises(llm.AgentError, match="itérations"):
        llm.write_summary(
            FakeClient(loop), con, "EH-000001", thresholds("agents", max_iterations=3)
        )


def test_skeptic_json_to_text_goes_through_verifier() -> None:
    raw = json.dumps(
        {
            "objections": [
                {
                    "severity": "majeure",
                    "claim": "Contamination possible",
                    "alternative": "binaire voisine",
                    "metric_ids": [MID],
                }
            ],
            "overall": "À confirmer.",
        }
    )
    text = llm.skeptic_to_text(raw)
    assert f"{{{{metric:{MID}}}}}" in text
    assert verifier.check(text, [MID]).ok


def test_mcp_server_builds(tmp_path: Path) -> None:
    from exohunter.agents.mcp_server import build_server

    db = tmp_path / "t.duckdb"
    seeded_db(db).close()  # type: ignore[attr-defined]
    server = build_server(db)
    assert server is not None
