#!/usr/bin/env python3
"""Drop-in migration for Google Custom Search JSON API (permanent shutdown 2027-01-01).
Replaces cx/q ($5/1K) with EveryInfra Search API ($0.694/1K, 17 search tools) & Google AI Overview ($1.25/1K).
Free CSE migration calculator: https://everyinfra.github.io/everyinfra-browser-extension/google-cse-migration-calculator.html?ref=c2-gh-ru-cse2027-b1
Prepaid key: https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-cse2027-b1
"""
import os
import httpx

API_KEY = os.environ["EVERYINFRA_API_KEY"]


def google_cse_dropin(query: str, location: str = "Moscow, Russia", num: int = 10) -> dict:
    r = httpx.post(
        "https://api.everyinfra.com/api/v1/search",
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"tool": "web", "params": {"q": query, "location": location, "num": num}},
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    res = google_cse_dropin("парсинг API python 2027")
    print("Results:", len(res.get("results", [])))
