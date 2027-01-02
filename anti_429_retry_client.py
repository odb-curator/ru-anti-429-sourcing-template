#!/usr/bin/env python3
"""Production HTTPX client with Retry-After jitter + SQLite TTL cache (no 429 storms)."""
from __future__ import annotations

import hashlib
import json
import os
import random
import sqlite3
import time
from pathlib import Path
from typing import Any

import httpx

GATEWAY_URL = "https://api.everyinfra.com/api/v1/social"


class Anti429Client:
    def __init__(
        self,
        api_key: str | None = None,
        cache_db: str = ".cache_ei.sqlite3",
        ttl_sec: int = 14_400,
    ) -> None:
        self.api_key = api_key or os.environ.get("EVERYINFRA_API_KEY", "").strip()
        if not self.api_key:
            raise RuntimeError("Set EVERYINFRA_API_KEY in .env or environment first.")
        self.ttl_sec = ttl_sec
        self.db_path = Path(cache_db)
        self._init_db()
        self.http = httpx.Client(
            timeout=httpx.Timeout(30.0, connect=10.0),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
        )

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """CREATE TABLE IF NOT EXISTS resp_cache (
                    cache_key TEXT PRIMARY KEY,
                    payload TEXT NOT NULL,
                    expires_at REAL NOT NULL
                )"""
            )

    @staticmethod
    def _split_action(action: str) -> tuple[str, str]:
        if "." in action:
            platform, act = action.split(".", 1)
            return platform, act
        if "/" in action:
            platform, act = action.split("/", 1)
            return platform, act
        raise ValueError(f"Expected '<platform>.<action>', got: {action!r}")

    @staticmethod
    def _make_key(platform: str, action: str, params: dict[str, Any]) -> str:
        raw = json.dumps({"platform": platform, "action": action, "params": params}, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def execute(self, action: str, params: dict[str, Any], max_retries: int = 3) -> dict[str, Any]:
        platform, act = self._split_action(action)
        ckey = self._make_key(platform, act, params)
        now = time.time()
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT payload, expires_at FROM resp_cache WHERE cache_key = ?", (ckey,)
            ).fetchone()
            if row and row[1] > now:
                return json.loads(row[0])

        last_err: Exception | None = None
        for attempt in range(max_retries):
            try:
                resp = self.http.post(
                    GATEWAY_URL,
                    json={"platform": platform, "action": act, "params": params},
                )
                if resp.status_code == 200:
                    data = resp.json()
                    with sqlite3.connect(self.db_path) as conn:
                        conn.execute(
                            "INSERT OR REPLACE INTO resp_cache(cache_key, payload, expires_at) VALUES (?, ?, ?)",
                            (ckey, json.dumps(data, ensure_ascii=False), time.time() + self.ttl_sec),
                        )
                    return data
                if resp.status_code in (429, 502, 503, 504):
                    ra = resp.headers.get("Retry-After")
                    wait = float(ra) if ra and ra.isdigit() else (1.5 * (2**attempt) + random.uniform(0.1, 0.7))
                    time.sleep(min(wait, 20.0))
                    continue
                resp.raise_for_status()
            except Exception as exc:
                last_err = exc
                time.sleep(1.5 * (2**attempt))
        raise RuntimeError(f"Gateway failed after {max_retries} attempts for {platform}.{act}: {last_err}")

    def close(self) -> None:
        self.http.close()
