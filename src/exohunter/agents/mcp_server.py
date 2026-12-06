"""Local MCP server (stdio), read-only on the exohunter database.

Start it with `uv run exohunter mcp`. The tools are the same as those of the agents
(exohunter.agents.tools); no tool writes to the database or accesses the network.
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
            "Read-only access to the exohunter results. To cite a value, use the marker "
            "{{metric:<metric_id>}}; never copy a number."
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
