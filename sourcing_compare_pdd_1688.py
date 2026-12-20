#!/usr/bin/env python3
"""Compare Pinduoduo ($5.56/1K) vs 1688 ($2.78/1K) sourcing prices -> landed RUB CSV."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from anti_429_retry_client import Anti429Client


def main() -> None:
    ap = argparse.ArgumentParser(description="Pinduoduo vs 1688 landed-cost calculator (RUB)")
    ap.add_argument("--keyword", required=True, help="Search keyword (CN or EN)")
    ap.add_argument("--cny-rub", type=float, default=13.8, help="CNY to RUB rate")
    ap.add_argument("--cargo-rub-per-kg", type=float, default=420.0, help="Cargo rate RUB/kg")
    ap.add_argument("--weight-kg", type=float, default=0.5, help="Estimated SKU weight in kg")
    ap.add_argument("--out", default="sourcing_pdd_vs_1688.csv", help="Output CSV path")
    args = ap.parse_args()

    client = Anti429Client()
    rows: list[dict[str, object]] = []
    try:
        pdd = client.execute("pinduoduo.search", {"keyword": args.keyword, "page": 1})
        for item in (pdd.get("data", {}).get("items") or [])[:10]:
            price_cny = float(item.get("price_cny") or 0)
            if price_cny <= 0:
                continue
            landed_rub = round(price_cny * args.cny_rub + args.cargo_rub_per_kg * args.weight_kg, 1)
            rows.append({
                "source": "pinduoduo",
                "id": item.get("goods_id", ""),
                "title": item.get("title", ""),
                "price_cny": price_cny,
                "landed_rub": landed_rub,
            })

        s1688 = client.execute("alibaba1688.search", {"keyword": args.keyword, "page": 1})
        for item in (s1688.get("data", {}).get("items") or [])[:10]:
            price_cny = float(item.get("price") or item.get("price_cny") or 0)
            if price_cny <= 0:
                continue
            landed_rub = round(price_cny * args.cny_rub + args.cargo_rub_per_kg * args.weight_kg, 1)
            rows.append({
                "source": "alibaba1688",
                "id": item.get("offer_id", item.get("id", "")),
                "title": item.get("title", ""),
                "price_cny": price_cny,
                "landed_rub": landed_rub,
            })
    finally:
        client.close()

    rows.sort(key=lambda r: float(r["landed_rub"]))
    out_path = Path(args.out)
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "id", "title", "price_cny", "landed_rub"])
        w.writeheader()
        w.writerows(rows)
    print(f"Saved {len(rows)} quotes to {out_path}")


if __name__ == "__main__":
    main()
