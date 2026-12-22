# cms-partd-prescribers builder

Builds and publishes the **CMS "Medicare Part D Prescribers - by Provider"**
public-use files, CY2013-2024 (12 annual editions), as one DuckDB:
`cms-partd-prescribers.duckdb` — one exact-VARCHAR table per edition at the
verified-unique grain prescriber NPI, plus the `prescribers_by_provider`
UNION ALL BY NAME view and the `sources` pin table.

Published dataset: https://huggingface.co/datasets/Nason/cms-partd-prescribers-database

## Layout

- `plan.json` — frozen source identity (catalog URL, data-api UUID + 2024
  alias, pinned byte size, row count, version tag like `RY26_P04_V20`, two
  frozen API sample rows) per edition; frozen 2026-12-22 from
  https://data.cms.gov/data.json and the data-api `/data/stats`.
- `build_database.py` — streaming one-year-at-a-time build: download (bounded
  retry, pinned bytes, 403 fatal) -> sha256 -> deterministic gzip under
  `sources/` -> strict all-VARCHAR ingest -> gates -> raw CSV deleted.
  Per-edition gates: live data-api row count == frozen plan == loaded rows;
  frozen API sample rows found exactly; full-cell equality vs an independent
  second CSV scan (EXCEPT ALL both directions); NPI uniqueness (required
  here); blank-cell census; zero NULLs in source columns.
- `tools/publish.py` — datapond-build exact-identity publication (sources
  commit, then database + DICTIONARY.md + release-manifest in one commit,
  then the card pinned to that revision; released python + R duckdb reader
  checks run before upload; everything re-verified at the final revision).
- `tools/check_source.py` — annual by-hand check: new catalog editions,
  vanished/resized pinned URLs, data-api row drift. No scheduler.
- `tests/` — fixture-level tests of the gates (suppression blanks kept as
  '', duplicate-grain handling, sample/row-count gates, gzip determinism).
- `evidence/` — per-edition gate evidence, finalize report, build receipt,
  release manifest, verification outputs.

## Build

```bash
python3 build_database.py --workdir WORK --year 2024          # newest first
python3 build_database.py --workdir WORK --years 2013-2023    # backfill
python3 build_database.py --workdir WORK --finalize \
        --build-receipt-out evidence/build-receipt.json
python3 tools/publish.py --db WORK/data/cms-partd-prescribers.duckdb \
        --coverage "CY2013..CY2024 (12 annual editions)"
```

Raw CSVs are not retained; `sources/*.csv.gz` (deterministic gzip, mtime=0)
plus SHA-256 receipts are the source evidence and are published with the
dataset.

## Semantics worth repeating

Claims, 30-day standardized fills, days' supply and beneficiary counts are
different measures and are never conflated or recomputed. `Tot_Drug_Cst` is
gross drug cost (all payers, no rebates/DIR netted out). CMS suppression
(values 1-10, plus '#' counter-suppression) arrives as blank strings and is
preserved as '' — never NULL, never zero, never derived by subtraction.
