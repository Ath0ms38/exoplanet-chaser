"""Serveur MCP local (stdio), en lecture seule sur la base exohunter.

Lancement : `uv run exohunter mcp`. Les outils sont les mêmes que ceux des agents
(exohunter.agents.tools) ; aucun outil n'écrit dans la base ni n'accède au réseau.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import duckdb

from exohunter.agents import tools


def build_server(db_path: Path) -> Any:
    from mcp.server.mcpserver import MCPServer

    server = MCPServer(
        "exohunter",
        instructions=(
            "Lecture seule des résultats exohunter. Pour citer une valeur, utiliser le marqueur "
            "{{metric:<metric_id>}} ; ne jamais recopier un chiffre."
        ),
    )

    def con() -> duckdb.DuckDBPyConnection:
        return duckdb.connect(str(db_path), read_only=True)

    @server.tool(description=tools.TOOL_SPECS[0]["description"])
    def get_candidate(cand_id: str) -> str:
        with con() as c:
            return json.dumps(tools.get_candidate(c, cand_id), ensure_ascii=False, default=str)

    @server.tool(description=tools.TOOL_SPECS[1]["description"])
    def list_metrics(cand_id: str, module: str | None = None) -> str:
        with con() as c:
            return json.dumps(
                tools.list_metrics(c, cand_id, module), ensure_ascii=False, default=str
            )

    @server.tool(description=tools.TOOL_SPECS[2]["description"])
    def list_novelty(cand_id: str) -> str:
        with con() as c:
            return json.dumps(tools.list_novelty(c, cand_id), ensure_ascii=False, default=str)

    @server.tool(description=tools.TOOL_SPECS[3]["description"])
    def get_score(cand_id: str) -> str:
        with con() as c:
            return json.dumps(tools.get_score(c, cand_id), ensure_ascii=False, default=str)

    return server
