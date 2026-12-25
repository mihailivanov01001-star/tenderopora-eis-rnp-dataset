#!/usr/bin/env python3
"""Reproducible verification script for TenderOpora EIS & FAS RNP open datasets (2023-2026)."""
from __future__ import annotations

import csv
import os
import statistics
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_csv(filename: str) -> list[dict[str, str]]:
    with (DATA_DIR / filename).open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def main() -> None:
    rnp_dec = load_csv("rnp-decades-44fz.csv")
    total_rnp = sum(int(r["records"]) for r in rnp_dec)
    by_year: dict[str, int] = {}
    for row in rnp_dec:
        y = row["year"].strip()
        by_year[y] = by_year.get(y, 0) + int(row["records"])

    rnp_sample = load_csv("rnp-grounds-sample.csv")
    grounds: dict[str, int] = {}
    durations: list[int] = []
    for row in rnp_sample:
        reason = (row.get("prichina") or "").strip().lower()
        if "одностороннего отказа" in reason:
            key = "unilateral_termination"
        elif "уклонение" in reason:
            key = "contract_evasion"
        elif "суда" in reason:
            key = "court_termination"
        else:
            key = "other"
        grounds[key] = grounds.get(key, 0) + 1
        di, de = (row.get("date_incl") or "").strip(), (row.get("date_excl") or "").strip()
        if di and de and (row.get("status") or "").strip().lower() == "исключено":
            d1 = datetime.strptime(di, "%d.%m.%Y")
            d2 = datetime.strptime(de, "%d.%m.%Y")
            diff = (d2 - d1).days
            if diff >= 0:
                durations.append(diff)

    konk = load_csv("konkurenciya-po-regionam-2026.csv")
    failed_konk = sum(1 for r in konk if (r.get("priznana_nesostoyavsheysya") or "").strip().lower() == "да")
    regions = sorted({(r.get("region") or "").strip() for r in konk if r.get("region")})
    okrugs = sorted({(r.get("okrug") or "").strip() for r in konk if r.get("okrug")})

    nesost = load_csv("nesostoyavshiesya-zakupki-2026.csv")
    price_bids = load_csv("chislo-zayavok-i-cena-2026.csv")

    assert total_rnp == 54190, f"Unexpected RNP total: {total_rnp}"
    assert len(rnp_sample) == 2468, f"Unexpected RNP sample size: {len(rnp_sample)}"
    assert len(durations) == 1180, f"Unexpected excluded count: {len(durations)}"
    assert statistics.median(durations) == 733.0, f"Unexpected median duration: {statistics.median(durations)}"
    assert len(konk) == 719, f"Unexpected regional competition rows: {len(konk)}"

    print("OK: All dataset assertions passed!")
    print(f"  RNP 44-FZ total (132 decades): {total_rnp:,} -> {by_year}")
    print(f"  RNP grounds sample (n={len(rnp_sample)}): {grounds}")
    print(f"  RNP excluded duration (n={len(durations)}): median={statistics.median(durations):.1f} days")
    print(f"  Regional competition (n={len(konk)}, {len(regions)} regions, {len(okrugs)} districts): failed={failed_konk} ({failed_konk/len(konk)*100:.1f}%)")
    print(f"  Failed tenders sample: {len(nesost)} rows | Bids vs price sample: {len(price_bids)} rows")


if __name__ == "__main__":
    main()
