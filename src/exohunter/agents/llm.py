"""Writer (module 8) and skeptic (module 9) agents on the Claude API (`anthropic` SDK).

Tool-call loop written by hand: each call is logged (agent_log table),
the number of iterations and tokens is capped (thresholds.yaml, agents section).
The agents only see read-only tools and must write no number:
the checker rejects any text that contains one outside the {{metric:…}} markers.
"""

from __future__ import annotations

import json
import time
import uuid
from dataclasses import dataclass, field
from typing import Any

import duckdb

from exohunter.agents import tools
from exohunter.store import utcnow
from exohunter.vetting import Thresholds

FALLBACK_BETA = "server-side-fallback-2026-07-01"

COMMON = """You are working on a pipeline that vets transiting planet candidates (TESS x Gaia DR4).
Absolute rules:
- You write NO number. Every value is cited with its marker {{metric:<metric_id>}} (identifier
  given by the list_metrics tool) or {{score:<cand_id>}} for the calibrated probability. Object
  identifiers (EH-…, TIC …, TOI …, Gaia DR4 …) are allowed.
- You never conclude that a "discovery" was made: you summarise what the tests say, their limits and
  what should be observed next.
- A "not_applicable" or "inconclusive" test proves nothing: say so.
- Write in English, clearly for a non-specialist reader."""

ORCHESTRATOR = (
    COMMON
    + """

Task: write the summary of the dossier of the given candidate (5 to 12 sentences): identity, TESS signal,
false-positive tests (TESS then Gaia), characterization, novelty, final status and useful next steps.
Use the tools before writing. Reply only with the text of the summary."""
)

SKEPTIC = (
    COMMON
    + """

Task: you are the skeptical reviewer. You are given the summary written by another agent. Look for
alternative explanations (background eclipsing binary, bound binary, instrumental systematic,
period alias, contamination), missing or too weak tests, and claims that the
metrics do not support. Check with the tools. Reply in JSON following the required schema."""
)

SKEPTIC_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "objections": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "claim": {"type": "string"},
                    "alternative": {"type": "string"},
                    "metric_ids": {"type": "array", "items": {"type": "string"}},
                    "severity": {"type": "string", "enum": ["low", "medium", "high"]},
                },
                "required": ["claim", "alternative", "metric_ids", "severity"],
                "additionalProperties": False,
            },
        },
        "overall": {"type": "string"},
    },
    "required": ["objections", "overall"],
    "additionalProperties": False,
}


class AgentError(RuntimeError):
    """The agent stopped (refusal, budget exceeded, truncated response)."""


@dataclass
class AgentResult:
    text: str
    tool_calls: int
    output_tokens: int
    model: str
    transcript: list[Any] = field(default_factory=list)


def make_client() -> Any:
    try:
        import anthropic
    except ImportError as exc:  # optional extra
        raise AgentError("anthropic SDK missing: uv sync --extra agents") from exc
    return anthropic.Anthropic()


def _block(b: Any, key: str) -> Any:
    return b.get(key) if isinstance(b, dict) else getattr(b, key, None)


def _log(
    con: duckdb.DuckDBPyConnection,
    agent: str,
    cand_id: str,
    tool: str,
    inp: Any,
    out: str,
    dur: float,
    tokens: int,
) -> None:
    con.execute(
        "INSERT INTO agent_log (call_id, agent, tool, input, output, duration_s, tokens, called_at, cand_id) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            uuid.uuid4().hex,
            agent,
            tool,
            json.dumps(inp, ensure_ascii=False),
            out[:20000],
            dur,
            tokens,
            utcnow(),
            cand_id,
        ],
    )


def run_agent(
    client: Any,
    con: duckdb.DuckDBPyConnection,
    agent: str,
    system: str,
    prompt: str,
    cand_id: str,
    th: Thresholds,
    output_format: dict[str, Any] | None = None,
) -> AgentResult:
    model = str(th.raw("model"))
    max_iter = th.i("max_iterations")
    budget = th.i("max_output_tokens_total")
    messages: list[Any] = [{"role": "user", "content": prompt}]
    output_config: dict[str, Any] = {"effort": str(th.raw("effort"))}
    if output_format is not None:
        output_config["format"] = {"type": "json_schema", "schema": output_format}
    kwargs: dict[str, Any] = {
        "model": model,
        "max_tokens": 16000,
        "system": system,
        "tools": tools.TOOL_SPECS,
        "thinking": {"type": "adaptive"},
        "output_config": output_config,
    }
    if th.cfg.get("agents.fallbacks"):
        kwargs["betas"] = [FALLBACK_BETA]
        kwargs["fallbacks"] = th.cfg.get("agents.fallbacks")
    used = calls = 0
    for _ in range(max_iter + 1):
        t_start = time.monotonic()
        resp = client.beta.messages.create(messages=messages, **kwargs)
        out_tokens = int(getattr(getattr(resp, "usage", None), "output_tokens", 0) or 0)
        used += out_tokens
        _log(
            con,
            agent,
            cand_id,
            "messages.create",
            {"stop_reason": resp.stop_reason},
            "",
            time.monotonic() - t_start,
            out_tokens,
        )
        if resp.stop_reason == "refusal":
            raise AgentError(f"{agent}: model refusal")
        if resp.stop_reason == "max_tokens":
            raise AgentError(f"{agent}: truncated response (max_tokens)")
        if used > budget:
            raise AgentError(f"{agent}: token budget exceeded ({used} > {budget})")
        messages.append({"role": "assistant", "content": resp.content})
        if resp.stop_reason == "pause_turn":
            continue
        uses = [b for b in resp.content if _block(b, "type") == "tool_use"]
        if resp.stop_reason != "tool_use" or not uses:
            text = "".join(
                _block(b, "text") or "" for b in resp.content if _block(b, "type") == "text"
            ).strip()
            return AgentResult(text, calls, used, model, messages)
        results = []
        for u in uses:
            calls += 1
            name, args = _block(u, "name"), dict(_block(u, "input") or {})
            t_tool = time.monotonic()
            try:
                content, is_error = tools.call(con, name, args), False
            except Exception as exc:
                content, is_error = f"Error: {exc}", True
            _log(con, agent, cand_id, name, args, content, time.monotonic() - t_tool, 0)
            results.append(
                {
                    "type": "tool_result",
                    "tool_use_id": _block(u, "id"),
                    "content": content,
                    "is_error": is_error,
                }
            )
        messages.append({"role": "user", "content": results})
    raise AgentError(f"{agent}: more than {max_iter} iterations")


def write_summary(
    client: Any, con: duckdb.DuckDBPyConnection, cand_id: str, th: Thresholds
) -> AgentResult:
    return run_agent(
        client, con, "orchestrator", ORCHESTRATOR, f"Candidate: {cand_id}", cand_id, th
    )


def critique(
    client: Any, con: duckdb.DuckDBPyConnection, cand_id: str, summary: str, th: Thresholds
) -> AgentResult:
    prompt = f"Candidate: {cand_id}\n\nSummary to review:\n<summary>\n{summary}\n</summary>"
    return run_agent(client, con, "skeptic", SKEPTIC, prompt, cand_id, th, SKEPTIC_SCHEMA)


def skeptic_to_text(raw: str) -> str:
    """Skeptic JSON → readable text (still submitted to the number checker)."""
    data = json.loads(raw)
    lines = []
    for o in data.get("objections", []):
        refs = " ".join(f"{{{{metric:{m}}}}}" for m in o.get("metric_ids", []))
        lines.append(
            f"- [{o['severity']}] {o['claim']} → {o['alternative']}"
            + (f" ({refs})" if refs else "")
        )
    lines.append("")
    lines.append(data.get("overall", ""))
    return "\n".join(lines).strip()
