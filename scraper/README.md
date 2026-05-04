# Marketing HQ - Scraper Module

Self-contained web scraping with anti-bot bypass and adaptive selectors.

## Overview

This scraper is **bundled** with Marketing HQ and installs into its own isolated virtual environment (`scraper/venv/`). This keeps scraping dependencies separate from the main application.

## Features

- **Basic Fetching** - Fast HTTP for static pages
- **Stealth Mode** - Bypass Cloudflare and bot detection
- **Dynamic Mode** - Full browser for JavaScript-heavy sites
- **SERP Scraping** - Google search results without API keys
- **Reddit Scraping** - Monitor subreddits and discussions
- **RSS Parsing** - Feed aggregation
- **Competitor Analysis** - Website structure analysis

## Setup

The scraper is automatically set up when you run the main setup:

```bash
./setup.sh
```

Or set up just the scraper:

```bash
python3 scraper/setup.py
```

## Usage

### Basic Scraping

```python
from scraper.scraper import fetch_basic, fetch_stealth, fetch_dynamic

# Simple static page
result = fetch_basic("https://example.com")
print(result["text"])

# Bypass bot protection
result = fetch_stealth("https://protected-site.com")

# JavaScript-heavy site
result = fetch_dynamic("https://spa-react-app.com")
```

### With CSS Selectors

```python
from scraper.scraper import fetch_basic

# Extract specific elements
result = fetch_basic(
    "https://example.com/products",
    selector=".product-title"
)
print(result["elements"])  # List of matching text
```

### Google SERP Scraping

```python
from scraper.scraper import fetch_serp, analyze_search_intent

# Get search results
serp = fetch_serp("best marketing automation tools", num_results=10)
for r in serp["results"]:
    print(f"{r['position']}. {r['title']} ({r['domain']})")

# Analyze search intent
intent = analyze_search_intent("buy running shoes online")
print(f"Intent: {intent['intent']} ({intent['confidence']}% confidence)")
```

### Reddit Monitoring

```python
from scraper.scraper import fetch_reddit, search_reddit

# Get hot posts from a subreddit
posts = fetch_reddit("marketing", sort="hot", limit=25)
for post in posts:
    print(f"{post['score']} upvotes: {post['title']}")

# Search Reddit
results = search_reddit("AI marketing tools", limit=10)
```

### Competitor Analysis

```python
from scraper.scraper import analyze_competitor

analysis = analyze_competitor("https://competitor.com")
print(f"Title: {analysis['title']}")
print(f"Headings: {analysis['headings']}")
print(f"Social Links: {analysis['social_links']}")
```

### RSS Feeds

```python
from scraper.scraper import fetch_rss

items = fetch_rss("https://example.com/feed.xml")
for item in items[:5]:
    print(f"{item['title']} - {item['link']}")
```

## API Reference

### Core Functions

| Function | Description | Use Case |
|----------|-------------|----------|
| `fetch_basic(url, selector)` | Fast HTTP fetch | Static pages, RSS |
| `fetch_stealth(url, selector)` | Anti-bot bypass | Protected sites |
| `fetch_dynamic(url, selector)` | Full browser | JavaScript apps |
| `fetch_auto(url, selector)` | Smart fallback | Unknown sites |

### Research Functions

| Function | Description |
|----------|-------------|
| `fetch_serp(query, num_results)` | Google search results |
| `fetch_keyword_suggestions(seed)` | Autocomplete suggestions |
| `analyze_search_intent(query)` | Intent classification |
| `fetch_reddit(subreddit, sort)` | Subreddit posts |
| `search_reddit(query)` | Reddit search |
| `fetch_rss(url)` | RSS/Atom feed parsing |
| `analyze_competitor(url)` | Website analysis |

### Utility Functions

| Function | Description |
|----------|-------------|
| `is_ready()` | Check if scraper is installed |
| `version()` | Get Scrapling version |

## Response Format

All fetch functions return:

```python
{
    "url": str,           # Requested URL
    "status": int,        # HTTP status code
    "text": str,          # Extracted text content
    "html": str,          # Raw HTML
    "elements": list,     # Matched selector elements (if selector provided)
    "success": bool,      # Whether fetch succeeded
    "error": str | None   # Error message if failed
}
```

## How It Works

```
marketing-hq/
├── scraper/
│   ├── scraper.py          # Main API (this file)
│   ├── setup.py            # Installation script
│   ├── requirements.txt    # Dependencies
│   └── venv/               # Isolated Python environment
│       ├── bin/python3
│       └── lib/python3.x/site-packages/
│           ├── scrapling/
│           ├── playwright/
│           └── ...
```

The scraper module:
1. Looks for its own virtual environment at `scraper/venv/`
2. Adds the venv's site-packages to Python path
3. Imports Scrapling from the isolated environment
4. Provides a clean API for Marketing HQ agents

## Troubleshooting

### "Scrapling not installed"

Run the setup:
```bash
python3 scraper/setup.py
```

### Browser download fails

Scrapling uses Playwright for browser automation. If browsers fail to download:

```bash
cd scraper
source venv/bin/activate
playwright install
```

### Memory issues

Stealth and dynamic modes use real browsers which consume more RAM. For low-memory systems:
- Use `fetch_basic()` when possible
- Set `headless=True` (default)
- Limit concurrent scrapes

## License

Same as Marketing HQ - MIT
