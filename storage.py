"""Simple JSON file storage for the POC."""

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).parent / "data" / "articles.json"


def load_articles() -> list[dict[str, Any]]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_articles(articles: list[dict[str, Any]]) -> None:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)


def merge_new(existing: list[dict], new: list[dict]) -> list[dict]:
    """Add new articles, skip duplicates by URL."""
    seen = {a["url"] for a in existing}
    merged = list(existing)
    added = 0

    for article in new:
        if article["url"] and article["url"] not in seen:
            seen.add(article["url"])
            merged.append(article)
            added += 1

    # Keep newest first
    merged.sort(key=lambda a: a["published_at"], reverse=True)
    print(f"  Added {added} new article(s). Total: {len(merged)}")
    return merged
