"""
AI News POC — fetch and view daily AI news.

Usage:
  python main.py fetch    → pull latest news from RSS feeds
  python main.py digest   → show today's news in the terminal
"""

import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml

from fetcher import fetch_rss
from storage import load_articles, merge_new, save_articles

CONFIG = Path(__file__).parent / "config.yaml"


def cmd_fetch() -> None:
    with open(CONFIG, encoding="utf-8") as f:
        config = yaml.safe_load(f)

    print("Fetching AI news...\n")
    all_new = []
    for source in config["sources"]:
        articles = fetch_rss(source["name"], source["url"])
        all_new.extend(articles)

    existing = load_articles()
    merged = merge_new(existing, all_new)
    save_articles(merged)
    print("\nDone.")


def cmd_digest() -> None:
    articles = load_articles()
    if not articles:
        print("No articles yet. Run: python main.py fetch")
        return

    today = datetime.now(timezone.utc).date()
    today_articles = [
        a for a in articles if a["published_at"][:10] == str(today)
    ]

    if not today_articles:
        print(f"No articles from today ({today}). Showing latest 10:\n")
        today_articles = articles[:10]
    else:
        print(f"AI News Digest — {today}\n{'=' * 40}\n")

    current_source = None
    for i, a in enumerate(today_articles, 1):
        if a["source"] != current_source:
            current_source = a["source"]
            print(f"\n[{current_source}]")
        print(f"  {i}. {a['title']}")
        print(f"     {a['url']}")
        if a.get("summary"):
            print(f"     {a['summary'][:120]}...")
        print()


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] not in ("fetch", "digest"):
        print(__doc__)
        sys.exit(1)

    command = sys.argv[1]
    if command == "fetch":
        cmd_fetch()
    elif command == "digest":
        cmd_digest()


if __name__ == "__main__":
    main()
