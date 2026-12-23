"""Tests for the Part D family builder (fixture-level; no network, no big files).

Run: python3 -m pytest tests/ -q   (from the repo root)
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

import build_database as bd  # noqa: E402


def test_plan_integrity():
    plan = bd.load_plan()
    files = plan["files"]
    years = sorted(f["year"] for f in files)
    assert years[0] == 2013 and years[-1] == 2024 and len(files) == 12
    for f in files:
        assert len(f["api_id"]) == 36
        assert f["url"].startswith("https://data.cms.gov/sites/default/files/")
        assert f["samples"], f["year"]
        # the grain columns must exist in the frozen API samples
        for g in plan["grain"]:
            assert g in f["samples"][0], (f["year"], g)
    # 2024 carries the catalog's alias id as well
    f24 = next(f for f in files if f["year"] == 2024)
    assert f24["api_id_alias"] and f24["api_id_alias"] != f24["api_id"]


def test_gzip_archive_deterministic_and_roundtrips(tmp_path):
    src = tmp_path / "x.csv"
    src.write_bytes(b"a,b\n1,\n")
    g1, g2 = tmp_path / "x1.gz", tmp_path / "x2.gz"
    r1 = bd.gzip_archive(src, g1)
    r2 = bd.gzip_archive(src, g2)
    assert r1 == r2                       # deterministic (mtime=0, no name)
    assert gzip.decompress(g1.read_bytes()) == src.read_bytes()


def _mini_plan(grain, grain_required, header, year=2024):
    return {
        "grain": list(grain),
        "grain_required": grain_required,
        "table_license": "test",
        "files": [],
    }


class _FakeResp:
    def __init__(self, payload):
        self._payload = payload
    def json(self):
        return self._payload


@pytest.fixture
def fixture_csv(tmp_path):
    p = tmp_path / "t.csv"
    # blanks (suppression), an embedded comma, a quoted quote, leading zeros,
    # raw float text as CMS writes it ("15.0", "255.88000000000002")
    p.write_text(
        'Prscrbr_NPI,Name,Tot_Clms,Tot_Benes,GE65_Sprsn_Flag,Tot_Drug_Cst\n'
        '0003000001,"Smith, Jr.",15.0,,*,255.88000000000002\n'
        '0003000002,"He said ""hi""",22,13,,10.5\n'
        '0003000003,X,11,,#,0.0\n',
        encoding="utf-8")
    return p


def _ingest(tmp_path, fixture_csv, monkeypatch, grain, grain_required, rows=3,
            samples=None):
    plan = _mini_plan(grain, grain_required, None)
    item = {"table": "t_2024", "year": 2024, "version_tag": "RY26_P04_V20",
            "api_id": "x" * 36, "api_id_alias": None, "title": "t", "rows": rows,
            "url": "https://example.invalid/t.csv",
            "samples": samples if samples is not None else
            [{"Prscrbr_NPI": "0003000001", "Tot_Benes": "",
              "GE65_Sprsn_Flag": "*",
              # API-normalized numerics must match the raw CSV float text
              "Tot_Clms": "15", "Tot_Drug_Cst": "255.88"}]}
    monkeypatch.setattr(bd.requests, "get",
                        lambda *a, **k: _FakeResp({"total_rows": rows, "found_rows": rows}))
    con = bd.connect_db(tmp_path / "t.duckdb", tmp_path)
    receipt = {"sha256": "s", "bytes": fixture_csv.stat().st_size,
               "gzip_sha256": "g", "gzip_bytes": 1,
               "retrieved_utc": "2026-12-22T00:00:00Z", "bytes_were_pinned": True}
    try:
        ev = bd.ingest_edition(con, plan, item, fixture_csv, receipt, lambda m: None)
        return con, ev
    except BaseException:
        con.close()
        raise


def test_end_to_end_fixture_ingest(tmp_path, fixture_csv, monkeypatch):
    con, ev = _ingest(tmp_path, fixture_csv, monkeypatch, ["Prscrbr_NPI"], True)
    try:
        # suppression blanks are '' (never NULL), distinct from zero
        assert con.execute("SELECT Tot_Benes FROM t_2024 WHERE Prscrbr_NPI='0003000001'")\
                  .fetchone()[0] == ""
        assert con.execute("SELECT count(*) FROM t_2024 WHERE Tot_Benes IS NULL")\
                  .fetchone()[0] == 0
        # provenance appended
        assert con.execute("SELECT DISTINCT source_year FROM t_2024").fetchone()[0] == 2024
        # NPI kept as text with leading zeros
        assert con.execute("SELECT typeof(Prscrbr_NPI), Prscrbr_NPI FROM t_2024 LIMIT 1")\
                  .fetchone() == ("VARCHAR", "0003000001")
        assert ev["candidate_key_unique"] is True
        assert ev["blank_cells"]["Tot_Benes"] == 2
        # sources row recorded with version tag and raw_retained=false
        assert con.execute("SELECT version_tag, raw_retained FROM sources").fetchone() \
            == ("RY26_P04_V20", False)
    finally:
        con.close()


def test_row_count_gate(tmp_path, fixture_csv, monkeypatch):
    with pytest.raises(SystemExit, match="loaded 3 rows"):
        _ingest(tmp_path, fixture_csv, monkeypatch, ["Prscrbr_NPI"], True, rows=4)


def test_duplicate_grain_recorded_not_repaired(tmp_path, monkeypatch):
    p = tmp_path / "d.csv"
    p.write_text('Prscrbr_NPI,Brnd_Name,Tot_Clms\n1,A,15\n1,A,16\n2,B,20\n')
    con, ev = _ingest(tmp_path, p, monkeypatch, ["Prscrbr_NPI", "Brnd_Name"], False,
                      samples=[{"Prscrbr_NPI": "1", "Brnd_Name": "A"}])
    try:
        assert ev["candidate_key_unique"] is False
        assert ev["duplicate_census"] == {"dup_groups": 1, "rows_in_dup_groups": 2,
                                          "max_group_size": 2}
        assert con.execute("SELECT count(*) FROM t_2024").fetchone()[0] == 3  # nothing dropped
    finally:
        con.close()


def test_duplicate_grain_fatal_when_required(tmp_path, monkeypatch):
    p = tmp_path / "d.csv"
    p.write_text('Prscrbr_NPI,Brnd_Name,Tot_Clms\n1,A,15\n1,A,16\n2,B,20\n')
    with pytest.raises(SystemExit, match="not unique"):
        _ingest(tmp_path, p, monkeypatch, ["Prscrbr_NPI", "Brnd_Name"], True,
                samples=[{"Prscrbr_NPI": "1", "Brnd_Name": "A"}])


def test_sample_gate_catches_mismatch(tmp_path, fixture_csv, monkeypatch):
    plan = _mini_plan(["Prscrbr_NPI"], True, None)
    item = {"table": "t_2024", "year": 2024, "version_tag": "RY26_P04_V20",
            "api_id": "x" * 36, "api_id_alias": None, "title": "t", "rows": 3,
            "url": "u", "samples": [{"Prscrbr_NPI": "9999999999"}]}
    monkeypatch.setattr(bd.requests, "get",
                        lambda *a, **k: _FakeResp({"total_rows": 3}))
    con = bd.connect_db(tmp_path / "t.duckdb", tmp_path)
    try:
        with pytest.raises(SystemExit, match="sample row not found"):
            bd.ingest_edition(con, plan, item, fixture_csv,
                              {"sha256": "s", "bytes": 1, "gzip_sha256": "g",
                               "gzip_bytes": 1, "retrieved_utc": "t",
                               "bytes_were_pinned": True}, lambda m: None)
    finally:
        con.close()


def test_gzip_direct_ingest(tmp_path, monkeypatch):
    """gzip_direct mode: ingest straight from the .csv.gz; blanks preserved."""
    import gzip as _gz
    raw = ('Prscrbr_NPI,Brnd_Name,Tot_Clms,Tot_Benes\n'
           '0003000001,DrugA,15.0,\n'
           '0003000002,DrugB,22,13\n')
    p = tmp_path / "t.csv.gz"
    with open(p, "wb") as out:
        g = _gz.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        g.write(raw.encode()); g.close()
    plan = _mini_plan(["Prscrbr_NPI", "Brnd_Name"], True, None)
    item = {"table": "t_2024", "year": 2024, "version_tag": "RY26_P04_V10",
            "api_id": "x" * 36, "api_id_alias": None, "title": "t", "rows": 2,
            "url": "u", "samples": [{"Prscrbr_NPI": "0003000001",
                                     "Tot_Clms": "15", "Tot_Benes": ""}]}
    monkeypatch.setattr(bd.requests, "get",
                        lambda *a, **k: _FakeResp({"total_rows": 2}))
    con = bd.connect_db(tmp_path / "t.duckdb", tmp_path)
    try:
        ev = bd.ingest_edition(con, plan, item, p,
                               {"sha256": "s", "bytes": len(raw), "gzip_sha256": "g",
                                "gzip_bytes": p.stat().st_size, "retrieved_utc": "t",
                                "bytes_were_pinned": True}, lambda m: None)
        assert ev["rows"] == 2 and ev["candidate_key_unique"] is True
        assert con.execute("SELECT Tot_Benes FROM t_2024 WHERE Brnd_Name='DrugA'")\
                  .fetchone()[0] == ""
    finally:
        con.close()


def test_download_to_gzip_reuses_verified_archive(tmp_path):
    import gzip as _gz
    raw = b"a,b\n1,2\n"
    sources = tmp_path / "sources"; sources.mkdir()
    rawdir = tmp_path / "raw"; rawdir.mkdir()
    gzp = sources / "t_2024.csv.gz"
    with open(gzp, "wb") as out:
        g = _gz.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        g.write(raw); g.close()
    item = {"table": "t_2024", "url": "u", "bytes": len(raw)}
    path, receipt = bd.download_to_gzip(item, rawdir, sources, lambda m: None)
    assert path == gzp and receipt["reused_prior_download"] is True
    assert receipt["bytes"] == len(raw)
    import hashlib as _h
    assert receipt["sha256"] == _h.sha256(raw).hexdigest()
    # a wrong-size prior archive is discarded, then download would be needed
    item2 = {"table": "t_2024", "url": "u", "bytes": len(raw) + 1}
    try:
        bd.download_to_gzip(item2, rawdir, sources, lambda m: None, attempts=1)
        raise AssertionError("should have tried to download and failed")
    except Exception:
        pass
    assert not gzp.exists()


def test_utf8_clean_replaces_only_invalid(tmp_path):
    import gzip as _gz
    # line 2 has an invalid sequence; line 3 has CMS's own pre-baked U+FFFD
    raw = (b"a,b\n"
           b"1,Mayag\xe3\x9cez\n"
           b"2,Concepci\xef\xbf\xbdn\n")
    src = tmp_path / "s.csv.gz"
    with open(src, "wb") as out:
        g = _gz.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        g.write(raw); g.close()
    cleaned = tmp_path / "c.csv.gz"
    path, info = bd.validate_or_clean_utf8_gzip(src, cleaned, lambda m: None)
    assert path == cleaned
    assert info["invalid_utf8_lines"] == [2]
    assert info["utf8_replacements"] == 2        # \xe3 and \x9c -> two U+FFFD
    got = _gz.decompress(cleaned.read_bytes()).decode("utf-8")
    assert "Mayag\ufffd\ufffdez" in got
    assert "Concepci\ufffdn" in got              # pre-baked FFFD untouched
    # a fully valid file is used as-is
    ok = tmp_path / "ok.csv.gz"
    with open(ok, "wb") as out:
        g = _gz.GzipFile(filename="", mode="wb", fileobj=out, mtime=0)
        g.write(b"a,b\n1,x\n"); g.close()
    path2, info2 = bd.validate_or_clean_utf8_gzip(ok, tmp_path / "no.csv.gz", lambda m: None)
    assert path2 == ok and info2["valid_utf8"] is True
