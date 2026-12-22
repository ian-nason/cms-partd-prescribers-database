#!/usr/bin/env python3
"""Annual check-source for this Part D family (no scheduler; run by hand).

One catalog GET + one data-api stats GET per pinned edition. Findings:
  * new annual editions in the official catalog beyond the pinned years
    (CMS adds the next CY roughly 16-18 months after year end, and may
    re-issue prior years — the by-provider family was re-issued 2026-08);
  * pinned CSV URLs that vanished or changed size;
  * row drift on pinned editions (the data-api stats no longer match).

Exit 0: nothing to do. Exit 2: findings printed (extend/refreeze by hand).
"""

from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
CATALOG = "https://data.cms.gov/data.json"


def get_json(url: str):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)


def head_size(url: str):
    req = urllib.request.Request(url, headers={"Range": "bytes=0-0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        cr = r.headers.get("Content-Range")
        return int(cr.split("/")[1]) if cr else None


def main() -> int:
    plan = json.loads((REPO / "plan.json").read_text(encoding="utf-8"))
    family_title = plan["files"][0]["title"].rsplit(" : ", 1)[0]
    pinned_years = {f["year"] for f in plan["files"]}
    findings = []

    cat = get_json(CATALOG)
    live = [d for d in cat["dataset"] if d.get("title", "").startswith(family_title + " :")]
    live_years = {int(d["temporal"][0]["startDate"][:4]) for d in live}
    new = sorted(live_years - pinned_years)
    if new:
        findings.append(f"NEW editions in the catalog: {new}")
    gone = sorted(pinned_years - live_years)
    if gone:
        findings.append(f"Pinned editions no longer in the catalog: {gone}")

    live_urls = {}
    for d in live:
        year = int(d["temporal"][0]["startDate"][:4])
        csvs = [x for x in d.get("distribution", []) if x.get("mediaType") == "text/csv"]
        if csvs:
            live_urls[year] = csvs[0]["downloadURL"]

    for f in plan["files"]:
        if live_urls.get(f["year"]) and live_urls[f["year"]] != f["url"]:
            findings.append(f"{f['year']}: catalog CSV URL changed "
                            f"(pinned {f['url']} -> {live_urls[f['year']]})")
        try:
            stats = get_json(
                f"https://data.cms.gov/data-api/v1/dataset/{f['api_id']}/data/stats")
            if stats.get("total_rows") != f["rows"]:
                findings.append(f"{f['year']}: data-api rows {stats.get('total_rows')} "
                                f"!= pinned {f['rows']}")
        except Exception as exc:  # noqa: BLE001 - report, never crash a check
            findings.append(f"{f['year']}: stats check failed ({exc})")
    # byte-size spot checks: oldest, middle, newest pinned URL
    files = sorted(plan["files"], key=lambda x: x["year"])
    for f in (files[0], files[len(files) // 2], files[-1]):
        if not f.get("bytes"):
            continue
        try:
            n = head_size(f["url"])
            if n is not None and n != f["bytes"]:
                findings.append(f"{f['year']}: pinned URL now serves {n} bytes "
                                f"!= pinned {f['bytes']}")
        except Exception as exc:  # noqa: BLE001
            findings.append(f"{f['year']}: size check failed ({exc})")

    if findings:
        print("check_source findings:")
        for x in findings:
            print(" -", x)
        return 2
    print("check_source: no new editions, no drift on pinned editions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
