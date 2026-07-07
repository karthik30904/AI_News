# AI News POC

Minimal proof-of-concept: fetch AI news from RSS feeds and view a daily digest.

## File Structure

```
poc/
├── main.py           # Entry point (fetch / digest commands)
├── fetcher.py        # RSS fetching logic
├── storage.py        # JSON file storage
├── config.yaml       # News source list
├── pyproject.toml    # Project metadata & dependencies (uv)
├── .python-version   # Python version for uv
├── data/
│   └── articles.json # Stored articles (created after first fetch)
└── README.md
```

## Setup

Requires [uv](https://docs.astral.sh/uv/) installed.

```powershell
cd poc

# Create virtual environment and install dependencies
uv sync
```

This creates a `.venv` folder in the project and installs all dependencies from `pyproject.toml`.

## Usage

```powershell
# 1. Fetch latest news from all sources
uv run python main.py fetch

# 2. View today's digest in the terminal
uv run python main.py digest
```

Or activate the venv manually:

```powershell
.\.venv\Scripts\Activate.ps1
python main.py fetch
python main.py digest
```

## What This Proves

- Multiple RSS sources can be fetched and merged
- Duplicates are skipped by URL
- A daily digest can be built from stored articles
- Config-driven sources (edit `config.yaml` to add/remove feeds)

## Next Step (Full System)

The real build adds: SQLite, web UI, user preferences, scheduling, Teams/Outlook delivery.
