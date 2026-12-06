from __future__ import annotations

from pathlib import Path

import pytest

from exohunter.store import DirtyTreeError, Metric, code_version, connect, start_run, write_metrics
from tests.conftest import git


def metric(value: float, verdict: str = "pass") -> Metric:
    return Metric(
        "EH-000001", "ST-000001", "phase0", "gaia_period", "P_bls", value, verdict, "h", "d"
    )


def test_reruns_do_not_collide_and_latest_view(tmp_path: Path) -> None:
    con = connect(tmp_path / "db.duckdb")
    r1 = start_run(con, "s", None, "v1", "c")
    write_metrics(con, r1, [metric(1.0)])
    r2 = start_run(con, "s", None, "v2", "c")
    write_metrics(con, r2, [metric(2.0)])
    assert con.execute("SELECT count(*) FROM metrics").fetchone() == (2,)
    latest = con.execute("SELECT value, code_version FROM metrics_latest").fetchall()
    assert latest == [(2.0, "v2")]
    assert metric(1.0).metric_id == "M-EH-000001-gaia_period-P_bls"


def test_invalid_verdict_rejected(tmp_path: Path) -> None:
    con = connect(tmp_path / "db.duckdb")
    run = start_run(con, "s", None, "v", "c")
    with pytest.raises(ValueError):
        write_metrics(con, run, [metric(1.0, verdict="maybe")])


def test_code_version_clean_and_dirty(tmp_path: Path) -> None:
    git(tmp_path, "init", "-q")
    (tmp_path / "f.txt").write_text("a")
    git(tmp_path, "add", "f.txt")
    git(tmp_path, "commit", "-q", "-m", "x")
    clean = code_version(tmp_path)
    assert len(clean) == 40
    (tmp_path / "f.txt").write_text("b")
    with pytest.raises(DirtyTreeError):
        code_version(tmp_path)
    assert code_version(tmp_path, allow_dirty=True) == f"{clean}-dirty"


def test_code_version_without_commit(tmp_path: Path) -> None:
    git(tmp_path, "init", "-q")
    with pytest.raises(DirtyTreeError):
        code_version(tmp_path)
    assert code_version(tmp_path, allow_dirty=True) == "uncommitted-dirty"


def test_latest_views_and_old_schema_migration(tmp_path: Path) -> None:
    import duckdb

    from exohunter.store import connect, start_run, write_metrics
    from exohunter.vetting import TestResult, Value

    db = tmp_path / "old.duckdb"
    raw = duckdb.connect(str(db))
    raw.execute(
        "CREATE TABLE agent_log (call_id TEXT PRIMARY KEY, agent TEXT NOT NULL, tool TEXT NOT NULL, "
        "input TEXT, output TEXT, duration_s DOUBLE, tokens INTEGER, called_at TIMESTAMP NOT NULL)"
    )
    raw.close()
    con = connect(db)  # migration : colonne cand_id ajoutée à une table existante
    cols = {r[0] for r in con.execute("DESCRIBE agent_log").fetchall()}
    assert "cand_id" in cols
    for value in (1.0, 2.0):
        run = start_run(con, "t", None, "v", "h")
        res = TestResult("odd_even", "vet_tess", [Value("sigma", value)], "pass", "note")
        write_metrics(con, run, res.to_metrics("EH-1", "ST-1", "h"))
    rows = con.execute("SELECT name, value, notes FROM metrics_latest ORDER BY name").fetchall()
    assert rows == [("sigma", 2.0, "note"), ("verdict", 1.0, "note")]
    assert con.execute("SELECT count(*) FROM metrics").fetchone()[0] == 4  # historique conservé


def test_empty_response_is_not_cached(tmp_path: Path) -> None:
    from exohunter.ingest.cache import Cache, EmptyResponse

    cache = Cache(tmp_path)
    with pytest.raises(EmptyResponse):
        cache.get_or_fetch("s", "p", "k", "bin", lambda: b"  \n", {})
    assert cache.lookup("s", "p", "k", "bin") is None
    assert cache.get_or_fetch("s", "p", "k", "bin", lambda: b"ok", {}).read_bytes() == b"ok"


def test_concurrent_fetch_of_same_entry_downloads_once(tmp_path: Path) -> None:
    import threading
    import time
    from concurrent.futures import ThreadPoolExecutor

    from exohunter.ingest.cache import Cache

    cache = Cache(tmp_path)
    calls = []
    lock = threading.Lock()

    def fetch() -> bytes:
        with lock:
            calls.append(1)
        time.sleep(0.2)
        return b"data"

    with ThreadPoolExecutor(4) as ex:
        out = list(ex.map(lambda _: cache.get_or_fetch("s", "p", "k", "bin", fetch, {}), range(4)))
    assert len(calls) == 1
    assert {c.read_bytes() for c in out} == {b"data"}
