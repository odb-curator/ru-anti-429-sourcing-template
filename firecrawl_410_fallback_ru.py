#!/usr/bin/env python3
"""Drop-in fallback for Firecrawl v1 HTTP 410 Gone & SerpApi timeouts (2027).

Uses EveryInfra unified REST API (184 live platforms / 1,917 data capabilities + 17 AI search tools,
pay-as-you-go USD, no monthly lock-in) to read pages or run live web search
at $0.694 / 1,000 requests. Failed synchronous calls are not charged.

Quick start:
    export EVERYINFRA_API_KEY="ei_live_..."
    python3 firecrawl_410_fallback_ru.py "https://example.com"
"""
from __future__ import annotations

import json
import os
import sys
import httpx


API_URL = "https://api.everyinfra.com/api/v1/search"


def read_or_search(target: str, mode: str = "read") -> dict:
    api_key = os.environ.get("EVERYINFRA_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "Set EVERYINFRA_API_KEY first -> https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-fc410-b1"
        )
    payload = (
        {"tool": "read", "params": {"url": target}}
        if mode == "read"
        else {"tool": "web", "params": {"q": target}}
    )
    with httpx.Client(timeout=25.0) as client:
        resp = client.post(
            API_URL,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
        )
        resp.raise_for_status()
        return resp.json()


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "https://everyinfra.com/en/docs"
    mode = "read" if arg.startswith("http") else "web"
    data = read_or_search(arg, mode=mode)
    print(json.dumps(data, ensure_ascii=False, indent=2)[:2000])
