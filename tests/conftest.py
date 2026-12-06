from __future__ import annotations

import io
import os
import shutil
import subprocess
from pathlib import Path

import pytest
from astropy.table import Table

ROOT = Path(__file__).resolve().parents[1]

# Calcul dans le processus de test (les remplacements de fonctions des tests y restent actifs).
os.environ["EXOHUNTER_WORKERS"] = "1"


def votable_bytes(table: Table) -> bytes:
    buf = io.BytesIO()
    table.write(buf, format="votable")
    return buf.getvalue()


def schema_table(columns: dict[str, list[tuple[str, str]]]) -> Table:
    """Table au format TAP_SCHEMA.columns : {table: [(colonne, unité), ...]}."""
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
    """Copie des configs dans un dépôt Git temporaire avec un commit."""
    root = tmp_path / "proj"
    root.mkdir()
    shutil.copytree(ROOT / "configs", root / "configs")
    (root / "pyproject.toml").write_text("[project]\nname='t'\n")
    (root / ".gitignore").write_text("data/\nreports/\ndocs/\n")
    git(root, "init", "-q", "-b", "main")
    git(root, "add", ".")
    git(root, "commit", "-q", "-m", "init")
    return root
