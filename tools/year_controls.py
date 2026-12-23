#!/usr/bin/env python3
"""Year-level control comparison across the three Part D prescriber releases.

For each calendar year, compares total claim counts and gross drug cost:

  * by-provider summary (sum over NPIs of Tot_Clms / Tot_Drug_Cst);
  * by-geography national rows (sum over drugs of Tot_Clms / Tot_Drug_Cst) —
    aggregated by CMS from ALL PDEs, the natural year-level control;
  * by-provider-and-drug detail (sum of Tot_Clms / Tot_Drug_Cst) — expected
    to be LOWER because the detail file excludes prescribers and
    prescriber-drug cells with fewer than 11 claims and suppresses 1-10.

Suppressed (blank) cells are counted, never valued: sums treat blank as
absent, and the report carries the blank-cell counts so the gap is explained
without exposing any small cell. Nothing is forced to reconcile.

Usage:
  python3 tools/year_controls.py --provider-db P.duckdb --geo-db G.duckdb
          [--detail-db D.duckdb] --out evidence/year-controls.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import duckdb


def year_sums(db: Path, table_prefix: str, where: str = "") -> dict[int, dict]:
    con = duckdb.connect(str(db), read_only=True)
    con.execute("SET memory_limit='2GB'")
    tables = [r[0] for r in con.execute(
        "SELECT table_name FROM duckdb_tables() WHERE schema_name='main' "
        "AND table_name LIKE ? ORDER BY table_name", [table_prefix + "_2%"]).fetchall()]
    out = {}
    for t in tables:
        year = int(t.rsplit("_", 1)[1])
        q = f"""
          SELECT
            count(*)                                                   AS rows,
            count(*) FILTER (WHERE Tot_Clms = '')                      AS clms_blank,
            sum(CAST(Tot_Clms AS BIGINT)) FILTER (WHERE Tot_Clms <> '') AS clms,
            count(*) FILTER (WHERE Tot_Drug_Cst = '')                  AS cost_blank,
            sum(CAST(Tot_Drug_Cst AS DOUBLE)) FILTER (WHERE Tot_Drug_Cst <> '') AS cost
          FROM {t} {where}"""
        r = con.execute(q).fetchone()
        out[year] = {"rows": r[0], "tot_clms_blank_cells": r[1], "tot_clms": r[2],
                     "tot_drug_cst_blank_cells": r[3],
                     "tot_drug_cst": round(r[4], 2) if r[4] is not None else None}
    con.close()
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider-db", type=Path, required=True)
    ap.add_argument("--geo-db", type=Path, required=True)
    ap.add_argument("--detail-db", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    prov = year_sums(a.provider_db, "prescribers_by_provider")
    geo = year_sums(a.geo_db, "prescribers_by_geography_and_drug",
                    where="WHERE Prscrbr_Geo_Lvl = 'National'")
    det = (year_sums(a.detail_db, "prescribers_by_provider_and_drug")
           if a.detail_db else {})

    years = sorted(set(prov) | set(geo) | set(det))
    rows = []
    for y in years:
        p, g, d = prov.get(y), geo.get(y), det.get(y)
        row = {"year": y, "provider_summary": p, "geography_national": g,
               "provider_drug_detail": d}
        if p and g and p["tot_clms"] and g["tot_clms"]:
            row["provider_vs_geo_clms_ratio"] = round(p["tot_clms"] / g["tot_clms"], 6)
            row["provider_vs_geo_cost_ratio"] = round(
                p["tot_drug_cst"] / g["tot_drug_cst"], 6)
        if d and g and d["tot_clms"] and g["tot_clms"]:
            row["detail_vs_geo_clms_coverage"] = round(d["tot_clms"] / g["tot_clms"], 6)
            row["detail_vs_geo_cost_coverage"] = round(
                d["tot_drug_cst"] / g["tot_drug_cst"], 6)
        rows.append(row)

    report = {
        "explanation": (
            "Geography national rows are CMS aggregates over ALL PDEs and serve as the "
            "year controls. The by-provider summary should track them closely but not "
            "exactly: cells of 1-10 are suppressed to blank in both files (blank cells "
            "are counted here, never valued, so sums understate by the suppressed "
            "amounts) and the files are aggregated independently by CMS. The "
            "provider-drug detail file is REDACTED by construction (prescribers <11 "
            "total claims and prescriber-drug cells <11 claims excluded), so its "
            "coverage ratios are expected to sit below 1 and MUST NOT be forced to "
            "reconcile. No suppressed value is derived by subtraction here or anywhere."),
        "years": rows,
    }
    a.out.write_text(json.dumps(report, indent=1))
    for r in rows:
        print(r["year"],
              "prov/geo clms", r.get("provider_vs_geo_clms_ratio"),
              "cost", r.get("provider_vs_geo_cost_ratio"),
              "| detail/geo clms", r.get("detail_vs_geo_clms_coverage"),
              "cost", r.get("detail_vs_geo_cost_coverage"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
