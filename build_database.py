#!/usr/bin/env python3
"""Build a CMS "Medicare Part D Prescribers" family database (faithful copy).

Generic over the family described by ``plan.json`` in the same directory:
one physical table per annual public-use edition, every source column kept as
an exact VARCHAR copy (identifiers, blanks/suppression markers and decimal
precision preserved byte-for-byte), plus row provenance ``source_year``
(INTEGER) and ``source_dataset_id`` (the CMS data-api dataset UUID).

Faithful-copy rules (same contract as the 2026-11/12 CMS utilization builds):

* blanks load as empty strings (''), never NULL, so CMS suppression markers
  (values 1-10 suppressed, counter-suppression) stay distinct from zeros and
  from NULL; no source column may contain NULL (asserted);
* nothing is ever deduplicated, imputed or recomputed; candidate-key
  uniqueness is CHECKED and recorded per edition (fatal only when the plan
  says ``grain_required``), never "fixed";
* one year at a time: download -> hash -> gzip archive -> ingest -> gates ->
  raw CSV deleted. Raw CSVs are NOT retained; the gzip archive plus hash
  receipts (``sources/<table>.json`` and the in-database ``sources`` table)
  are the source evidence.

Per-edition gates (all must pass before the raw file is deleted):
  pinned byte size (when the plan pins one); row count == frozen plan ==
  live data-api stats at build time; every frozen API sample row found
  exactly; full-cell equality between the loaded table and an independent
  second CSV scan (EXCEPT ALL both directions); blank-cell census recorded;
  zero NULLs in source columns; candidate-key uniqueness checked/recorded.

Usage:
  python3 build_database.py --workdir WORK [--year 2024 | --years 2013-2023 | --all]
                            [--finalize] [--build-receipt-out PATH]
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import time
from pathlib import Path

import requests

REPO = Path(__file__).resolve().parent
PLAN_PATH = REPO / "plan.json"
RESERVE_BYTES = 5 * 1024**3


def utcnow() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(chunk), b""):
            h.update(b)
    return h.hexdigest()


def quote(ident: str) -> str:
    return '"' + ident.replace('"', '""') + '"'


def load_plan() -> dict:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    files = plan["files"]
    years = sorted(f["year"] for f in files)
    assert years == list(range(years[0], years[-1] + 1)), "editions must be contiguous"
    assert len({f["table"] for f in files}) == len(files)
    assert len({f["api_id"] for f in files}) == len(files)
    for f in files:
        assert re.fullmatch(r"[a-z0-9_]+", f["table"])
        assert f["rows"] > 0 and f["samples"]
        assert re.fullmatch(r"[A-Z0-9_]+", f["version_tag"])
    return plan


def mem_available_gib() -> float:
    with open("/proc/meminfo") as fh:
        for line in fh:
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) / 1024**2
    return 0.0


def require_memory(log, floor_gib: float = 3.0, max_wait_s: int = 1800) -> None:
    start = time.time()
    while True:
        m = mem_available_gib()
        if m >= floor_gib:
            return
        if time.time() - start > max_wait_s:
            raise SystemExit(f"available memory stayed below {floor_gib} GiB for {max_wait_s}s")
        log(f"memory gate: {m:.1f} GiB available < {floor_gib}; waiting 60s")
        time.sleep(60)


# ---------------------------------------------------------------------------
# per-edition pipeline

def download(item: dict, raw_dir: Path, log, attempts: int = 4) -> tuple[Path, dict]:
    """Bounded retry around transient network failures (fresh download each
    try; partials never resumed; SystemExit gates never retried; 403 fatal)."""
    part = raw_dir / (item["table"] + ".partial")
    for i in range(1, attempts + 1):
        try:
            return _download_once(item, raw_dir, log)
        except requests.exceptions.HTTPError as exc:
            part.unlink(missing_ok=True)
            if exc.response is not None and exc.response.status_code == 403:
                raise SystemExit(f"{item['table']}: HTTP 403 from the source — stopping "
                                 f"per run rules (report, do not retry)")
            if i == attempts:
                raise
            log(f"download attempt {i}/{attempts} failed ({exc}); retrying in 60s")
            time.sleep(60)
        except (requests.exceptions.RequestException, OSError) as exc:
            part.unlink(missing_ok=True)
            if i == attempts:
                raise
            log(f"download attempt {i}/{attempts} failed ({type(exc).__name__}: {exc}); "
                f"retrying in 60s")
            time.sleep(60)
    raise AssertionError("unreachable")


def _download_once(item: dict, raw_dir: Path, log) -> tuple[Path, dict]:
    target = raw_dir / (item["table"] + ".csv")
    part = raw_dir / (item["table"] + ".partial")
    if part.exists():
        raise SystemExit(f"{part}: retained partial download needs inspection")
    pinned = item.get("bytes")
    if pinned and target.exists() and target.stat().st_size == pinned:
        # a prior attempt completed the download but failed a later gate;
        # reuse the complete pinned-size file (sha256 recomputed fresh)
        started = utcnow()
        digest = sha256_file(target)
        log(f"reusing complete prior download {target.name}: {pinned} bytes "
            f"sha256={digest[:16]}…")
        return target, {"url": item["url"], "bytes": pinned, "sha256": digest,
                        "retrieved_utc": started, "completed_utc": utcnow(),
                        "bytes_were_pinned": True, "reused_prior_download": True}
    cap = pinned if pinned else item.get("max_bytes", 1 << 31)
    h = hashlib.sha256()
    n = 0
    started = utcnow()
    with requests.get(item["url"], stream=True, timeout=(15, 120),
                      headers={"Accept-Encoding": "identity"}) as r:
        r.raise_for_status()
        with part.open("xb") as fh:
            for block in r.iter_content(1 << 20):
                n += len(block)
                if n > cap:
                    raise SystemExit(f"{item['table']}: source larger than "
                                     f"{'pinned ' + str(pinned) if pinned else 'cap ' + str(cap)}"
                                     f" bytes — upstream drift, stopping")
                if shutil.disk_usage(raw_dir).free < RESERVE_BYTES + len(block):
                    raise SystemExit("disk reserve would be breached; stopping")
                fh.write(block)
                h.update(block)
    if pinned and n != pinned:
        raise SystemExit(f"{item['table']}: downloaded {n} bytes != pinned {pinned}")
    part.rename(target)
    receipt = {"url": item["url"], "bytes": n, "sha256": h.hexdigest(),
               "retrieved_utc": started, "completed_utc": utcnow(),
               "bytes_were_pinned": bool(pinned)}
    log(f"downloaded {item['table']}: {n} bytes sha256={receipt['sha256'][:16]}…")
    return target, receipt


def download_to_gzip(item: dict, raw_dir: Path, sources_dir: Path, log,
                     attempts: int = 4) -> tuple[Path, dict]:
    """gzip_direct mode (plan flag): the HTTP body is hashed and byte-counted
    raw but written straight into the deterministic gzip archive, so the raw
    CSV never exists on disk and the transient footprint is the gzip + the
    growing database only. A finished archive (from a prior attempt) under
    sources/ or the workdir is reused after decompress-verifying the pinned
    raw byte count and recomputing the raw sha256."""
    gz_work = raw_dir / (item["table"] + ".csv.gz")
    pinned = item.get("bytes")
    for prior in (sources_dir / (item["table"] + ".csv.gz"), gz_work):
        if prior.exists():
            h = hashlib.sha256()
            n = 0
            started = utcnow()
            try:
                with gzip.open(prior, "rb") as fh:
                    for block in iter(lambda: fh.read(1 << 20), b""):
                        h.update(block)
                        n += len(block)
            except OSError as exc:
                log(f"prior archive {prior} unreadable ({exc}); discarding")
                prior.unlink(missing_ok=True)
                continue
            if pinned and n != pinned:
                log(f"prior archive {prior} holds {n} raw bytes != pinned {pinned}; discarding")
                prior.unlink(missing_ok=True)
                continue
            receipt = {"url": item["url"], "bytes": n, "sha256": h.hexdigest(),
                       "retrieved_utc": started, "completed_utc": utcnow(),
                       "bytes_were_pinned": bool(pinned),
                       "reused_prior_download": True, "gzip_direct": True}
            gzh = hashlib.sha256()
            gzn = 0
            with open(prior, "rb") as fh:
                for block in iter(lambda: fh.read(1 << 20), b""):
                    gzh.update(block)
                    gzn += len(block)
            receipt.update({"gzip_sha256": gzh.hexdigest(), "gzip_bytes": gzn})
            log(f"reusing prior archive {prior.name}: raw {n} bytes "
                f"sha256={receipt['sha256'][:16]}…")
            return prior, receipt
    part = raw_dir / (item["table"] + ".csv.gz.partial")
    for i in range(1, attempts + 1):
        part.unlink(missing_ok=True)
        try:
            cap = pinned if pinned else item.get("max_bytes", 1 << 33)
            h = hashlib.sha256()
            n = 0
            started = utcnow()
            with requests.get(item["url"], stream=True, timeout=(15, 120),
                              headers={"Accept-Encoding": "identity"}) as r:
                r.raise_for_status()
                with part.open("xb") as out:
                    gz = gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
                    for block in r.iter_content(1 << 20):
                        n += len(block)
                        if n > cap:
                            raise SystemExit(f"{item['table']}: source larger than "
                                             f"{cap} bytes — upstream drift, stopping")
                        if shutil.disk_usage(raw_dir).free < RESERVE_BYTES + len(block):
                            raise SystemExit("disk reserve would be breached; stopping")
                        gz.write(block)
                        h.update(block)
                    gz.close()
            if pinned and n != pinned:
                raise SystemExit(f"{item['table']}: downloaded {n} bytes != pinned {pinned}")
            part.rename(gz_work)
            gzh = hashlib.sha256()
            gzn = 0
            with open(gz_work, "rb") as fh:
                for block in iter(lambda: fh.read(1 << 20), b""):
                    gzh.update(block)
                    gzn += len(block)
            receipt = {"url": item["url"], "bytes": n, "sha256": h.hexdigest(),
                       "retrieved_utc": started, "completed_utc": utcnow(),
                       "bytes_were_pinned": bool(pinned), "gzip_direct": True,
                       "gzip_sha256": gzh.hexdigest(), "gzip_bytes": gzn}
            log(f"downloaded+gzipped {item['table']}: raw {n} bytes "
                f"sha256={receipt['sha256'][:16]}… gz {gzn} bytes")
            return gz_work, receipt
        except requests.exceptions.HTTPError as exc:
            part.unlink(missing_ok=True)
            if exc.response is not None and exc.response.status_code == 403:
                raise SystemExit(f"{item['table']}: HTTP 403 from the source — stopping "
                                 f"per run rules (report, do not retry)")
            if i == attempts:
                raise
            log(f"download attempt {i}/{attempts} failed ({exc}); retrying in 60s")
            time.sleep(60)
        except (requests.exceptions.RequestException, OSError) as exc:
            part.unlink(missing_ok=True)
            if i == attempts:
                raise
            log(f"download attempt {i}/{attempts} failed ({type(exc).__name__}: {exc}); "
                f"retrying in 60s")
            time.sleep(60)
    raise AssertionError("unreachable")


def validate_or_clean_utf8_gzip(gz_path: Path, cleaned_path: Path, log) -> tuple[Path, dict]:
    """Scan a gzip'd CSV for invalid UTF-8. If every line decodes, use it as
    is. Otherwise write a cleaned deterministic gzip in which ONLY the invalid
    byte sequences are replaced by U+FFFD (exactly what CMS itself shipped in
    other rows of the same files), and record every affected line number and
    the replacement count. The original archive (original bytes) is what gets
    published under sources/; nothing is dropped or reordered."""
    invalid_lines: list[int] = []
    replacements = 0
    with gzip.open(gz_path, "rb") as fh:
        for i, line in enumerate(fh):
            if not any(b > 127 for b in line):
                continue
            try:
                line.decode("utf-8")
            except UnicodeDecodeError:
                invalid_lines.append(i + 1)
    if not invalid_lines:
        return gz_path, {"valid_utf8": True, "invalid_utf8_lines": [],
                         "utf8_replacements": 0, "ingested_from": "original archive"}
    log(f"{gz_path.name}: {len(invalid_lines)} line(s) with invalid UTF-8 "
        f"(lines {invalid_lines[:20]}{'…' if len(invalid_lines) > 20 else ''}); "
        f"writing cleaned copy with U+FFFD for the invalid sequences only")
    with gzip.open(gz_path, "rb") as src, open(cleaned_path, "wb") as rawout:
        out = gzip.GzipFile(filename="", mode="wb", fileobj=rawout, mtime=0)
        for line in src:
            try:
                line.decode("utf-8")
                out.write(line)
            except UnicodeDecodeError:
                fixed = line.decode("utf-8", "replace")
                pre_fffd = line.count(b"\xef\xbf\xbd")
                replacements += fixed.count("\ufffd") - pre_fffd
                out.write(fixed.encode("utf-8"))
        out.close()
    return cleaned_path, {"valid_utf8": False, "invalid_utf8_lines": invalid_lines,
                          "utf8_replacements": replacements,
                          "ingested_from": "utf8-cleaned copy (original archive published)"}


def gzip_archive(csv_path: Path, gz_path: Path) -> dict:
    h = hashlib.sha256()
    n = 0
    with open(csv_path, "rb") as src, open(gz_path, "wb") as out:
        gz = gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        for block in iter(lambda: src.read(1 << 20), b""):
            gz.write(block)
        gz.close()
    with open(gz_path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
            n += len(block)
    return {"gzip_sha256": h.hexdigest(), "gzip_bytes": n}


def csv_header(path: Path) -> list[str]:
    if path.name.endswith(".gz"):
        import io
        with gzip.open(path, "rb") as raw:
            fh = io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")
            return next(csv.reader(fh))
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return next(csv.reader(fh))


def ingest_edition(con, plan: dict, item: dict, csv_path: Path,
                   source_receipt: dict, log) -> dict:
    table = item["table"]
    grain = plan["grain"]
    header = csv_header(csv_path)
    assert len({c.lower() for c in header}) == len(header), "duplicate source column names"
    assert not {"source_year", "source_dataset_id"} & {c.lower() for c in header}
    missing_grain = [c for c in grain if c not in header]
    assert not missing_grain, f"grain columns missing from source: {missing_grain}"
    if item.get("expected_columns"):
        assert header == item["expected_columns"], (
            f"{table}: source header deviates from the frozen plan")

    # live API row count at build time (primary id; alias cross-checked if present)
    stats = requests.get(
        f"https://data.cms.gov/data-api/v1/dataset/{item['api_id']}/data/stats",
        timeout=60).json()
    if stats.get("total_rows") != item["rows"]:
        raise SystemExit(f"{table}: live API total_rows {stats} != frozen plan {item['rows']} "
                         f"— upstream revision; record and re-freeze before building")

    con.execute("BEGIN")
    con.execute(
        f"CREATE TABLE {quote(table)} AS SELECT *, ?::INTEGER AS source_year, "
        f"?::VARCHAR AS source_dataset_id FROM read_csv(?, header=true, all_varchar=true, "
        f"strict_mode=true, ignore_errors=false, force_not_null=?)",
        [item["year"], item["api_id"], str(csv_path), header])
    n = con.execute(f"SELECT count(*) FROM {quote(table)}").fetchone()[0]
    if n != item["rows"]:
        raise SystemExit(f"{table}: loaded {n} rows != plan/API {item['rows']}")

    # Frozen API sample rows must exist. The data-api normalizes numeric text
    # (CSV "43.0" / "255.88000000000002" -> API "43" / "255.88"), so numeric
    # cells match by value (tiny relative tolerance for float-repr artifacts);
    # blanks and non-numeric cells still match exactly. The cell-level
    # integrity gate is the independent full-scan EXCEPT ALL below, not this.
    cols = [r[0] for r in con.execute(f"DESCRIBE {quote(table)}").fetchall()]
    for sample in item.get("samples", []):
        shared = [k for k in sample if k in cols]
        assert shared, "API sample has no shared columns"
        preds, params = [], []
        for k in shared:
            v = "" if sample[k] is None else str(sample[k])
            qk = quote(k)
            if v == "":
                preds.append(f"{qk} = ''")
            else:
                preds.append(
                    f"({qk} = ? OR (TRY_CAST({qk} AS DOUBLE) IS NOT NULL AND "
                    f"TRY_CAST(? AS DOUBLE) IS NOT NULL AND "
                    f"abs(TRY_CAST({qk} AS DOUBLE) - TRY_CAST(? AS DOUBLE)) <= "
                    f"1e-9 * greatest(1.0, abs(TRY_CAST(? AS DOUBLE)))))")
                params += [v, v, v, v]
        found = con.execute(
            f"SELECT 1 FROM {quote(table)} WHERE {' AND '.join(preds)} LIMIT 1",
            params).fetchone()
        if not found:
            raise SystemExit(f"{table}: frozen API sample row not found exactly")

    # candidate-key uniqueness: CHECKED and recorded, never repaired
    gcols = ", ".join(quote(c) for c in grain)
    distinct = con.execute(
        f"SELECT count(*) FROM (SELECT DISTINCT {gcols} FROM {quote(table)})").fetchone()[0]
    grain_unique = distinct == n
    dup_census = None
    if not grain_unique:
        dup_census = con.execute(
            f"SELECT count(*) AS dup_groups, sum(cnt) AS rows_in_dup_groups, max(cnt) AS worst "
            f"FROM (SELECT count(*) AS cnt FROM {quote(table)} GROUP BY {gcols} "
            f"HAVING count(*) > 1)").fetchone()
        dup_census = {"dup_groups": dup_census[0], "rows_in_dup_groups": dup_census[1],
                      "max_group_size": dup_census[2]}
        log(f"{table}: candidate key {grain} NOT unique: {dup_census}")
        if plan.get("grain_required"):
            con.execute("ROLLBACK")
            raise SystemExit(f"{table}: required grain {grain} not unique ({distinct} != {n})")

    # full-cell equality: loaded table (source columns only) vs independent scan
    src_cols = ", ".join(quote(c) for c in header)
    fnn = "[" + ", ".join("'" + c + "'" for c in header) + "]"
    scan = (f"SELECT {src_cols} FROM read_csv('{csv_path}', header=true, all_varchar=true, "
            f"strict_mode=true, ignore_errors=false, force_not_null={fnn})")
    d1 = con.execute(f"SELECT count(*) FROM (SELECT {src_cols} FROM {quote(table)} "
                     f"EXCEPT ALL {scan})").fetchone()[0]
    d2 = con.execute(f"SELECT count(*) FROM ({scan} EXCEPT ALL "
                     f"SELECT {src_cols} FROM {quote(table)})").fetchone()[0]
    if d1 or d2:
        raise SystemExit(f"{table}: full-cell equality failed ({d1}/{d2} differing rows)")

    # blank census (suppression markers are '', kept distinct from NULL)
    aggs = []
    for c in header:
        aggs.append(f"count(*) FILTER (WHERE {quote(c)} = '')")
        aggs.append(f"count(*) FILTER (WHERE {quote(c)} IS NULL)")
    row = con.execute("SELECT " + ", ".join(aggs) + f" FROM {quote(table)}").fetchone()
    blanks = {c: row[2 * i] for i, c in enumerate(header)}
    nulls = [row[2 * i + 1] for i in range(len(header))]
    assert not any(nulls), f"{table}: NULLs appeared in source columns (must be '')"

    con.execute(
        "INSERT INTO _metadata VALUES (?,?,?,?,?,?,current_timestamp)",
        [table, n, item["title"], len(cols), item["url"], plan["table_license"]])
    con.execute(
        "INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        [table, item["year"], item["version_tag"], item["api_id"],
         item.get("api_id_alias"), item["url"], source_receipt["sha256"],
         source_receipt["bytes"], source_receipt["gzip_sha256"],
         source_receipt["gzip_bytes"], source_receipt["retrieved_utc"], False])
    con.execute("COMMIT")
    con.execute("CHECKPOINT")

    evidence = {
        "status": "passed", "table": table, "year": item["year"],
        "version_tag": item["version_tag"], "rows": n,
        "source_sha256": source_receipt["sha256"], "source_bytes": source_receipt["bytes"],
        "bytes_were_pinned": source_receipt["bytes_were_pinned"],
        "gzip_sha256": source_receipt["gzip_sha256"], "gzip_bytes": source_receipt["gzip_bytes"],
        "raw_csv_retained": False,
        "api_stats_at_build": stats,
        "rows_match_frozen_plan": True,
        "full_cell_equality": True,
        "candidate_key": list(plan["grain"]),
        "candidate_key_unique": grain_unique,
        "duplicate_census": dup_census,
        "blank_cells": blanks,
        "null_cells_in_source_columns": 0,
        "checked_utc": utcnow(),
    }
    log(f"{table}: {n} rows, all gates passed (key unique={grain_unique})")
    return evidence


def connect_db(db_path: Path, workdir: Path):
    import duckdb
    tmp = workdir / "duckdb-tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(db_path))
    con.execute("SET memory_limit='3GB'")
    con.execute("SET threads=2")
    con.execute(f"SET temp_directory='{tmp}'")
    con.execute("SET preserve_insertion_order=false")
    con.execute("CREATE TABLE IF NOT EXISTS _metadata(table_name VARCHAR PRIMARY KEY, "
                "row_count BIGINT, description VARCHAR, column_count INTEGER, "
                "source_url VARCHAR, license VARCHAR, built_at TIMESTAMP)")
    con.execute("CREATE TABLE IF NOT EXISTS sources(table_name VARCHAR PRIMARY KEY, "
                "year INTEGER, version_tag VARCHAR, api_id VARCHAR, api_id_alias VARCHAR, "
                "url VARCHAR, csv_sha256 VARCHAR, csv_bytes BIGINT, gzip_sha256 VARCHAR, "
                "gzip_bytes BIGINT, retrieved_utc VARCHAR, raw_retained BOOLEAN)")
    return con


def finalize(con, plan: dict, evidence_dir: Path, log, years: str | None = None) -> dict:
    """Finalize over all plan editions, or over the explicit inclusive year
    range ``years`` ("lo-hi") when the release deliberately covers a subset
    (the subset is stated in the evidence and the card; nothing is implied)."""
    files = sorted(plan["files"], key=lambda f: f["year"])
    if years:
        lo, hi = (int(x) for x in years.split("-"))
        files = [f for f in files if lo <= f["year"] <= hi]
        assert files, f"no plan editions inside {years}"
    done = {r[0] for r in con.execute("SELECT table_name FROM sources").fetchall()}
    missing = [f["table"] for f in files if f["table"] not in done]
    if missing:
        raise SystemExit(f"cannot finalize, editions missing: {missing}")
    extra = sorted(done - {f["table"] for f in files})
    if extra:
        raise SystemExit(f"database holds editions outside the finalize scope: {extra}")

    union = " UNION ALL BY NAME ".join(f"SELECT * FROM {quote(f['table'])}" for f in files)
    con.execute(f"CREATE OR REPLACE VIEW {quote(plan['family_view'])} AS {union}")

    counts = {f["table"]: con.execute(f"SELECT count(*) FROM {quote(f['table'])}").fetchone()[0]
              for f in files}
    total_rows = sum(counts.values())
    assert total_rows == sum(f["rows"] for f in files)
    srcn = con.execute("SELECT count(*) FROM sources").fetchone()[0]
    assert srcn == len(files)
    con.execute("DELETE FROM _metadata WHERE table_name='sources'")
    con.execute("INSERT INTO _metadata VALUES ('sources', ?, "
                "'Pinned source identity: one row per ingested CMS public-use CSV "
                "(URL, version tag, SHA-256, bytes, data-api UUID; raw CSVs not retained, "
                "gzip archives published under sources/)', 12, ?, ?, current_timestamp)",
                [srcn, plan["catalog_url"], plan["table_license"]])

    sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")
    from datapond_build.metadata import build_columns_table, export_dictionary

    n_cols = build_columns_table(con, join_hints=plan.get("join_hints") or None,
                                 tables=[f["table"] for f in files] + ["sources"])
    log(f"_columns rebuilt: {n_cols} rows")

    export_dictionary(con, REPO / "DICTIONARY.md",
                      title=plan["dictionary_title"],
                      intro=plan["dictionary_intro"], style="registry",
                      tables=[f["table"] for f in files] + ["sources"])

    con.execute("CHECKPOINT")
    report = {
        "coverage_years": [f["year"] for f in files],
        "total_rows_year_tables": total_rows,
        "per_table_rows": counts,
        "sources_rows": srcn,
        "family_view": plan["family_view"],
        "finalized_utc": utcnow(),
    }
    (evidence_dir / "finalize-report.json").write_text(json.dumps(report, indent=1))
    log(f"finalized: total_rows={total_rows} over {len(files)} editions")
    return report


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workdir", type=Path, required=True)
    ap.add_argument("--year", type=int)
    ap.add_argument("--years", help="inclusive range like 2013-2023")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--finalize", action="store_true")
    ap.add_argument("--finalize-years", help="finalize over this inclusive year range "
                    "only (explicit partial coverage; stated in evidence and the card)")
    ap.add_argument("--build-receipt-out", type=Path)
    a = ap.parse_args()

    plan = load_plan()
    workdir = a.workdir
    raw_dir = workdir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    sources_dir = REPO / "sources"
    sources_dir.mkdir(exist_ok=True)
    evidence_dir = REPO / "evidence"
    evidence_dir.mkdir(exist_ok=True)
    logf = open(workdir / "build.log", "a")

    def log(msg: str) -> None:
        line = f"[{utcnow()}] {msg}"
        print(line, flush=True)
        logf.write(line + "\n")
        logf.flush()

    db_path = workdir / "data" / plan["db_name"]
    db_path.parent.mkdir(parents=True, exist_ok=True)

    years: list[int] = []
    if a.all:
        years = sorted(f["year"] for f in plan["files"])
    elif a.years:
        lo, hi = a.years.split("-")
        years = [f["year"] for f in sorted(plan["files"], key=lambda f: f["year"])
                 if int(lo) <= f["year"] <= int(hi)]
    elif a.year:
        years = [a.year]

    con = connect_db(db_path, workdir)
    try:
        for year in years:
            item = next(f for f in plan["files"] if f["year"] == year)
            if con.execute("SELECT 1 FROM sources WHERE table_name=?",
                           [item["table"]]).fetchone():
                log(f"{item['table']}: already ingested, skipping")
                continue
            log(f"=== {item['table']} ===")
            require_memory(log)
            if plan.get("gzip_direct"):
                gz_path, receipt = download_to_gzip(item, raw_dir, sources_dir, log)
                cleaned = raw_dir / (item["table"] + ".cleaned.csv.gz")
                csv_path, utf8 = validate_or_clean_utf8_gzip(gz_path, cleaned, log)
                receipt["utf8"] = utf8
            else:
                csv_path, receipt = download(item, raw_dir, log)
                receipt.update(gzip_archive(csv_path, sources_dir / (item["table"] + ".csv.gz")))
                gz_path = None
            require_memory(log)
            ev = ingest_edition(con, plan, item, csv_path, receipt, log)
            if receipt.get("utf8"):
                ev["utf8"] = receipt["utf8"]
            (sources_dir / (item["table"] + ".json")).write_text(json.dumps(receipt, indent=1))
            (evidence_dir / f"edition-{year}.json").write_text(json.dumps(ev, indent=1))
            if plan.get("gzip_direct"):
                final_gz = sources_dir / (item["table"] + ".csv.gz")
                if gz_path != final_gz:
                    shutil.move(str(gz_path), final_gz)   # ORIGINAL bytes published
                if csv_path != gz_path:
                    csv_path.unlink()                     # cleaned copy is derivable
                log(f"  raw CSV never materialized; original gzip retained "
                    f"({receipt['gzip_bytes']} bytes) under sources/")
            else:
                csv_path.unlink()   # raw not retained; gzip + hashes are the evidence
                log(f"  raw CSV deleted; gzip retained ({receipt['gzip_bytes']} bytes)")

        if a.finalize:
            require_memory(log)
            finalize(con, plan, evidence_dir, log, years=a.finalize_years)
            if a.build_receipt_out:
                sys.path.insert(0, "/home/inason/datapond-maintenance/datapond-build/src")
                from datapond_build.publish import detect_build_provenance
                a.build_receipt_out.write_text(
                    json.dumps(detect_build_provenance(), indent=1))
                log(f"build receipt written to {a.build_receipt_out}")
    finally:
        con.close()
        logf.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
