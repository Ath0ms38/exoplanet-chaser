"""Agents rédacteur (module 8) et sceptique (module 9) sur l'API Claude (SDK `anthropic`).

Boucle d'appels d'outils écrite à la main : chaque appel est journalisé (table agent_log),
le nombre d'itérations et de jetons est plafonné (thresholds.yaml, section agents).
Les agents ne voient que des outils en lecture seule et ne doivent écrire aucun chiffre :
le vérificateur rejette tout texte qui en contient hors des marqueurs {{metric:…}}.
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

COMMON = """Tu travailles sur un pipeline qui vérifie des candidats planètes en transit (TESS × Gaia DR4).
Règles absolues :
- Tu n'écris AUCUN chiffre. Toute valeur se cite par son marqueur {{metric:<metric_id>}} (identifiant
  donné par l'outil list_metrics) ou {{score:<cand_id>}} pour la probabilité calibrée. Les identifiants
  d'objets (EH-…, TIC …, TOI …, Gaia DR4 …) sont permis.
- Tu ne conclus jamais à une « découverte » : tu résumes ce que disent les tests, leurs limites et ce
  qu'il faudrait observer ensuite.
- Un test « not_applicable » ou « inconclusive » ne prouve rien : dis-le.
- Écris en français, de façon claire pour un lecteur non spécialiste."""

ORCHESTRATOR = (
    COMMON
    + """

Tâche : rédiger la synthèse du dossier du candidat indiqué (5 à 12 phrases) : identité, signal TESS,
tests de faux positifs (TESS puis Gaia), caractérisation, nouveauté, statut final et suites utiles.
Consulte les outils avant d'écrire. Réponds uniquement par le texte de la synthèse."""
)

SKEPTIC = (
    COMMON
    + """

Tâche : tu es le relecteur sceptique. On te donne la synthèse d'un autre agent. Cherche les
explications alternatives (binaire à éclipses de fond, binaire liée, systématique instrumentale,
alias de période, contamination), les tests manquants ou trop faibles, et les affirmations que les
métriques ne soutiennent pas. Vérifie avec les outils. Réponds en JSON selon le schéma imposé."""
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
                    "severity": {"type": "string", "enum": ["faible", "moyenne", "forte"]},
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
    """Arrêt de l'agent (refus, budget dépassé, réponse tronquée)."""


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
    except ImportError as exc:  # extra facultatif
        raise AgentError("SDK anthropic absent : uv sync --extra agents") from exc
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
            raise AgentError(f"{agent} : refus du modèle")
        if resp.stop_reason == "max_tokens":
            raise AgentError(f"{agent} : réponse tronquée (max_tokens)")
        if used > budget:
            raise AgentError(f"{agent} : budget de jetons dépassé ({used} > {budget})")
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
                content, is_error = f"Erreur : {exc}", True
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
    raise AgentError(f"{agent} : plus de {max_iter} itérations")


def write_summary(
    client: Any, con: duckdb.DuckDBPyConnection, cand_id: str, th: Thresholds
) -> AgentResult:
    return run_agent(
        client, con, "orchestrator", ORCHESTRATOR, f"Candidat : {cand_id}", cand_id, th
    )


def critique(
    client: Any, con: duckdb.DuckDBPyConnection, cand_id: str, summary: str, th: Thresholds
) -> AgentResult:
    prompt = f"Candidat : {cand_id}\n\nSynthèse à relire :\n<synthese>\n{summary}\n</synthese>"
    return run_agent(client, con, "skeptic", SKEPTIC, prompt, cand_id, th, SKEPTIC_SCHEMA)


def skeptic_to_text(raw: str) -> str:
    """JSON du sceptique → texte lisible (toujours soumis au vérificateur de chiffres)."""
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
