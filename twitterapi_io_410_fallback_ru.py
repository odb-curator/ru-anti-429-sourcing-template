#!/usr/bin/env python3
"""Drop-in migration for kaitoeasyapi / TwitterAPI.io HTTP 410 Gone (discontinued 2026-12-19).
Maps user/info, user/last_tweets, tweet/advanced_search, tweet/replies -> EveryInfra sync twitter.* endpoints ($0.556-$0.792/1K, Pay-as-you-go USD, Card or USDT).
Free migration helper: https://everyinfra.github.io/everyinfra-browser-extension/twitterapi-io-migration-tool.html?ref=c2-gh-ru-tw410-b1
Prepaid key: https://everyinfra.com/ru/prepaid?ref=c2-gh-ru-tw410-b1
"""
import os
import httpx

API_KEY = os.environ["EVERYINFRA_API_KEY"]
ENDPOINT = "https://api.everyinfra.com/api/v1/social"


def call_twitter(action: str, params: dict) -> dict:
    r = httpx.post(
        ENDPOINT,
        headers={"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"},
        json={"platform": "twitter", "action": action, "params": params},
        timeout=30.0,
    )
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    print("Profile ($0.556/1K):", len(call_twitter("profile", {"username": "elonmusk"}).get("results", [])))
    print("Search ($0.792/1K):", len(call_twitter("search", {"keyword": "python scraping"}).get("results", [])))
