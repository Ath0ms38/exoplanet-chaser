from __future__ import annotations

import io
import os
import shutil
import subprocess
from pathlib import Path

import pytest
from astropy.table import Table

ROOT = Path(__file__).resolve().parents[1]

# Computation inside the test process (function replacements made by the tests stay active there).
os.environ["EXOHUNTER_WORKERS"] = "1"


def votable_bytes(table: Table) -> bytes:
    buf = io.BytesIO()
    table.write(buf, format="votable")
    return buf.getvalue()


def schema_table(columns: dict[str, list[tuple[str, str]]]) -> Table:
    """Table in the TAP_SCHEMA.columns format: {table: [(column, unit), ...]}."""
    rows = []
    for tname, cols in columns.items():
        for cname, unit in cols:
            rows.append((tname, cname, "double", unit, "", f"desc {cname}"))
    return Table(
        rows=rows, names=["table_name", "column_name", "datatype", "unit", "ucd", "description"]
    )


def git(cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.email=t@example.invalid", "-c", "user.name=test", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
    )


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """Copy of the configs in a temporary Git repository with one commit."""
    root = tmp_path / "proj"
    root.mkdir()
    shutil.copytree(ROOT / "configs", root / "configs")
    (root / "pyproject.toml").write_text("[project]\nname='t'\n")
    (root / ".gitignore").write_text("data/\nreports/\ndocs/\n")
    git(root, "init", "-q", "-b", "main")
    git(root, "add", ".")
    git(root, "commit", "-q", "-m", "init")
    return root
