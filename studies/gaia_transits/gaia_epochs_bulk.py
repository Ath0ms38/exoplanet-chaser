"""Gaia DR4 epoch photometry (G, BP, RP) of one source, from the ESA bulk-download repository
(CDN), without going through DataLink.

Why: DataLink answered 503 to every request on 6 December 2026. The bulk repository contains
the complete epoch_photometry table, as Parquet files of ~225 MB partitioned by sky
region/sector.

Method (no unnecessary data is downloaded):
1. the `_data_file_sizes.txt` indexes (list of files and sizes) are cached;
2. the source's region/sector is found in the small VariPlanetaryTransit files (~6 kB each):
   the source is listed there because it has a Gaia transit solution. A suggested region
   (`--region-hint`) is tried first; otherwise all the files are scanned;
3. for each EpochPhotometry file of that region/sector, only the Parquet footer (metadata) is
   read with partial HTTP requests (Range); the min/max `source_id` statistics of each row
   group show which one contains the source;
4. only that row group is downloaded, then filtered on `source_id`;
5. the source's rows are written to the cache (`data/raw/gaia/epoch_photometry_bulk/`) with
   their provenance: file URL, row group index, bytes read.

Usage:
    uv run python studies/gaia_transits/gaia_epochs_bulk.py 2008099972007162368 \
        --region-hint 31323/sector_001 [--verify file.parquet]
"""

from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path
from typing import Any

import httpx
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "transit_astrometry"))
from common import CTX

CDN = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
VPT_DIR = "Variability/VariPlanetaryTransit/"
EPOCH_DIR = "Photometry/EpochPhotometry/"
INDEX = "_data_file_sizes.txt"
UA = {"User-Agent": "exohunter/0.1 (research pipeline)"}
TIMEOUT = 300.0


def _client() -> httpx.Client:
    return httpx.Client(headers=UA, timeout=TIMEOUT, follow_redirects=True)


class RangeFile(io.RawIOBase):
    """Read-only remote file, read with partial HTTP requests (a 206 response is required)."""

    def __init__(self, client: httpx.Client, url: str, size: int) -> None:
        self.client, self.url, self.size = client, url, size
        self.pos = 0
        self.fetched = 0
        self.requests = 0

    def seekable(self) -> bool:
        return True

    def readable(self) -> bool:
        return True

    def tell(self) -> int:
        return self.pos

    def seek(self, offset: int, whence: int = 0) -> int:
        base = {0: 0, 1: self.pos, 2: self.size}[whence]
        self.pos = base + offset
        return self.pos

    def readinto(self, buf: Any) -> int:
        n = min(len(buf), self.size - self.pos)
        if n <= 0:
            return 0
        r = self.client.get(self.url, headers={"Range": f"bytes={self.pos}-{self.pos + n - 1}"})
        if r.status_code != 206:
            raise RuntimeError(f"{self.url}: HTTP {r.status_code} (partial request refused)")
        data = r.content[:n]
        buf[: len(data)] = data
        self.pos += len(data)
        self.fetched += len(data)
        self.requests += 1
        return len(data)


def _get(client: httpx.Client, url: str) -> bytes:
    r = client.get(url)
    r.raise_for_status()
    return r.content


def index(client: httpx.Client, product_dir: str) -> list[tuple[str, int]]:
    """Product index: (relative path `data/region=…/sector_…/x.parquet`, size in bytes)."""
    url = CDN + product_dir + INDEX
    key = product_dir.strip("/").replace("/", "_")
    cached = CTX.cache.get_or_fetch(
        "gaia", "bulk_index", key, "txt", lambda: _get(client, url), {"url": url}
    )
    out = []
    for line in cached.read_bytes().decode().splitlines():
        parts = line.split("\t")
        if len(parts) == 2 and parts[0].endswith(".parquet"):
            out.append((parts[0].removeprefix("./"), int(parts[1])))
    return out


def _partition(path: str) -> str:
    """`data/region=31323/sector_001/x.parquet` → `31323/sector_001`."""
    region, sector = path.split("/")[1:3]
    return f"{region.removeprefix('region=')}/{sector}"


def locate(client: httpx.Client, source_id: int, hint: str | None) -> tuple[str, str]:
    """Region/sector of the source, from the (small) VariPlanetaryTransit files."""
    files = index(client, VPT_DIR)
    if hint:
        files.sort(key=lambda f: _partition(f[0]) != hint)  # suggested region first
    for path, _size in files:
        url = CDN + VPT_DIR + path
        cached = CTX.cache.get_or_fetch(
            "gaia",
            "vpt_bulk",
            Path(path).stem,
            "parquet",
            lambda url=url: _get(client, url),  # type: ignore[misc]
            {"url": url},
        )
        ids = pq.read_table(io.BytesIO(cached.read_bytes()), columns=["source_id"])["source_id"]
        if pc.any(pc.equal(ids, source_id)).as_py():
            return _partition(path), url
    raise LookupError(f"source {source_id} not found in VariPlanetaryTransit")


def fetch_rows(
    client: httpx.Client, source_id: int, partition: str, origin: dict[str, Any]
) -> bytes:
    """Read the footers of the partition's files, download only the row group that contains
    the source and return its rows (Parquet). `origin` is filled in place."""
    files = [(p, s) for p, s in index(client, EPOCH_DIR) if _partition(p) == partition]
    scanned: list[dict[str, Any]] = []
    for path, size in files:
        url = CDN + EPOCH_DIR + path
        rf = RangeFile(client, url, size)
        pf = pq.ParquetFile(io.BufferedReader(rf, buffer_size=1 << 20))
        col = pf.schema_arrow.get_field_index("source_id")
        footer_bytes = rf.fetched
        hit = None
        for g in range(pf.metadata.num_row_groups):
            st = pf.metadata.row_group(g).column(col).statistics
            if st is not None and st.has_min_max and st.min <= source_id <= st.max:
                hit = g
                break
        scanned.append({"file": path, "footer_bytes": footer_bytes, "row_group": hit})
        print(f"  {Path(path).name}: footer {footer_bytes / 1e3:.0f} kB", flush=True)
        if hit is None:
            continue
        table = pf.read_row_group(hit)
        rows = table.filter(pc.equal(table["source_id"], source_id))
        print(
            f"  row group {hit}/{pf.metadata.num_row_groups}: {table.num_rows} rows, "
            f"{rows.num_rows} for the source; {rf.fetched / 1e6:.1f} MB read",
            flush=True,
        )
        if rows.num_rows == 0:
            continue  # min ≤ id ≤ max without the source: keep going (unsorted files)
        origin.update(
            {
                "file_url": url,
                "file_size": size,
                "row_group": hit,
                "num_row_groups": pf.metadata.num_row_groups,
                "row_group_rows": table.num_rows,
                "bytes_fetched_this_file": rf.fetched,
                "range_requests_this_file": rf.requests,
                "files_scanned": scanned,
                "bytes_fetched_total": sum(s["footer_bytes"] for s in scanned[:-1]) + rf.fetched,
            }
        )
        sink = io.BytesIO()
        pq.write_table(rows, sink)
        return sink.getvalue()
    raise LookupError(f"source {source_id} not found in the EpochPhotometry files of {partition}")


def epochs(source_id: int, region_hint: str | None = None) -> pa.Table:
    """epoch_photometry rows of the source (from the cache if already downloaded)."""
    key = str(source_id)
    cached = CTX.cache.lookup("gaia", "epoch_photometry_bulk", key, "parquet")
    if cached is None:
        with _client() as client:
            partition, vpt_url = locate(client, source_id, region_hint)
            print(f"source {source_id}: partition {partition} ({vpt_url})", flush=True)
            origin: dict[str, Any] = {
                "method": "bulk CDN, Parquet row group via HTTP Range",
                "source_id": source_id,
                "partition": partition,
                "located_with": vpt_url,
                "user_agent": UA["User-Agent"],
            }
            cached = CTX.cache.get_or_fetch(
                "gaia",
                "epoch_photometry_bulk",
                key,
                "parquet",
                lambda: fetch_rows(client, source_id, partition, origin),
                origin,
            )
    return pq.read_table(io.BytesIO(cached.read_bytes()))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("source_id", type=int)
    ap.add_argument("--region-hint", help="e.g. 31323/sector_001 (tried first)")
    ap.add_argument("--verify", type=Path, help="reference Parquet: identical rows?")
    args = ap.parse_args()
    table = epochs(args.source_id, args.region_hint)
    meta = CTX.cache.lookup("gaia", "epoch_photometry_bulk", str(args.source_id), "parquet")
    assert meta is not None
    print(f"{table.num_rows} rows, {table.num_columns} columns; cache {meta.path}")
    print(f"sha256 {meta.sha256}")
    o = meta.meta.get("origin", {})
    if "file_url" in o:
        print(f"file {o['file_url']} row group {o['row_group']}, {o['bytes_fetched_total']} bytes")
    if args.verify:
        ref = pq.read_table(args.verify)
        same = ref.num_rows == table.num_rows and ref.sort_by("transit_id").equals(
            table.select(ref.column_names).sort_by("transit_id")
        )
        print(f"comparison with {args.verify.name}: {'identical' if same else 'DIFFERENT'}")
        if not same:
            sys.exit(1)


if __name__ == "__main__":
    main()
