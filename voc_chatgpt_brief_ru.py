#!/usr/bin/env python3
"""Pull live Trustpilot + Reddit + TikTok VoC signals for ChatGPT for Marketing briefs.

Get API Key ($0/month, USD/USDT, 184 platforms / 1,914 endpoints):
  https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-tpl-b1
Open-source agent skill:
  https://github.com/everyinfra/everyinfra-agent-plugins/tree/main/marketing-voc-research
"""
from __future__ import annotations

import argparse
from pathlib import Path

from anti_429_retry_client import Anti429Client


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a live VoC Markdown brief for ChatGPT for Marketing")
    ap.add_argument("--brand", required=True, help="Competitor brand name (e.g. brightdata)")
    ap.add_argument("--domain", required=True, help="Competitor domain for Trustpilot (e.g. brightdata.com)")
    ap.add_argument("--out", default="voc_chatgpt_brief.md", help="Output Markdown path")
    args = ap.parse_args()

    client = Anti429Client()
    lines = [
        f"# Live VoC Campaign Brief: {args.brand}",
        "",
        "Paste this file directly into **ChatGPT for Marketing** or **Claude** to ground ad copy and positioning in real customer objections.",
        "",
    ]
    try:
        tp_res = client.execute("trustpilot.reviews", {"domain": args.domain, "page": 1})
        tp_items = (tp_res.get("data", {}).get("reviews") or [])[:8]
        lines.append("## 1. Trustpilot Verbatim Objections")
        for r in tp_items:
            stars = r.get("rating", "?")
            text = str(r.get("text", "")).replace("\n", " ").strip()[:240]
            lines.append(f"- `[{stars}★]` {text}")

        rd_res = client.execute("reddit.painpoint", {"query": f"{args.brand} alternative", "limit": 8})
        rd_items = (rd_res.get("data", {}).get("posts") or rd_res.get("data", {}).get("items") or [])[:8]
        lines.append("")
        lines.append("## 2. Reddit Buyer Painpoints & Switching Triggers")
        for p in rd_items:
            title = str(p.get("title", "")).strip()
            url = str(p.get("url", "")).strip()
            lines.append(f"- {title} ({url})")

        tt_res = client.execute("tiktok.search", {"keyword": args.brand, "count": 5})
        tt_items = (tt_res.get("data", {}).get("videos") or tt_res.get("data", {}).get("items") or [])[:5]
        lines.append("")
        lines.append("## 3. TikTok Creator Mentions")
        for v in tt_items:
            desc = str(v.get("desc") or v.get("title") or "").replace("\n", " ").strip()[:200]
            lines.append(f"- {desc}")
    finally:
        client.close()

    out = Path(args.out)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Saved live VoC brief to {out} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
