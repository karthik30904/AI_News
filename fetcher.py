"""Fetch AI news from RSS feeds."""

from datetime import datetime, timezone
from typing import Any

import feedparser
import httpx


def fetch_rss(name: str, url: str, limit: int = 5) -> list[dict[str, Any]]:
    """Fetch latest entries from one RSS feed."""
    articles = []

    try:
        response = httpx.get(url, timeout=15.0, follow_redirects=True)
        response.raise_for_status()
        feed = feedparser.parse(response.text)
    except Exception as exc:
        print(f"  [ERROR] {name}: {exc}")
        return articles

    for entry in feed.entries[:limit]:
        published = entry.get("published_parsed") or entry.get("updated_parsed")
        if published:
            pub_date = datetime(*published[:6], tzinfo=timezone.utc).isoformat()
        else:
            pub_date = datetime.now(timezone.utc).isoformat()

        summary = entry.get("summary", "")
        if len(summary) > 200:
            summary = summary[:200].rsplit(" ", 1)[0] + "..."

        articles.append(
            {
                "title": entry.get("title", "No title").strip(),
                "url": entry.get("link", "").strip(),
                "source": name,
                "summary": summary,
                "published_at": pub_date,
            }
        )

    print(f"  [OK] {name}: {len(articles)} articles")
    return articles
