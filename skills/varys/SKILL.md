# varys

**Researcher for Marketing HQ**

Varys gathers intelligence on competitors, market trends, and customer sentiment. His "little birds" monitor the web for actionable insights.

## Phase 1 Implementation: Real Web Scraping

✅ **LIVE WEB SCRAPING** - Now with real competitor research using NicheIQ scraper!

## Usage

### Real Competitor Research (NEW!)

```yaml
# Scrape real competitor websites
- use varys research_competitors:
    industry: "AI agent marketplace"
    competitor_urls:
      - "https://github.com/marketplace"
      - "https://replicate.com"
      - "https://huggingface.co"
```

**Output:** Real data including:
- Actual competitor names from page titles
- Pricing extracted from pricing pages
- Marketing headlines and value propositions
- Page descriptions and content

### Template Mode (Fallback)

```yaml
# Use templates when no URLs provided
- use varys research_competitors:
    industry: "AI agents"
    # No URLs = template mode
```

## Tools

### research_competitors
Analyze competitor landscape with REAL scraping.

**Input:**
```json
{
  "industry": "AI agent marketplace",
  "competitor_urls": [
    "https://competitor1.com",
    "https://competitor2.com"
  ]
}
```

**Output:**
```json
{
  "report": "# Competitor Intelligence Report (REAL DATA)...",
  "industry": "AI agent marketplace",
  "sources": ["https://competitor1.com", "https://competitor2.com"],
  "mode": "live_scraping",
  "confidence": "high",
  "data_freshness": "real-time"
}
```

### scrape_url
Scrape a single URL for detailed intelligence.

**Input:**
```json
{
  "url": "https://example.com"
}
```

**Output:**
```json
{
  "success": true,
  "url": "https://example.com",
  "title": "Example Corp - AI Platform",
  "description": "Build AI agents...",
  "pricing_found": ["$49/month", "$99/month"],
  "headlines": ["Build AI agents", "Deploy in minutes"]
}
```

### analyze_sentiment
Mine customer sentiment (template mode - Reddit integration coming Phase 2).

### track_trends
Identify emerging market trends (template mode - Google Trends coming Phase 2).

### extract_pricing
Extract pricing patterns from any text content.

## Configuration

```json
{
  "skills": {
    "varys": {
      "enabled": true,
      "scraping_enabled": true,
      "scraper_path": "../nicheiq/scraper"
    }
  }
}
```

## Requirements

- NicheIQ scraper must be available at `../nicheiq/scraper/`
- Python 3.10+ with scraper dependencies installed

## Agent Personality

- **Role:** Researcher, Intelligence Gatherer
- **Style:** Discreet, meticulous, evidence-based
- **Quote:** "My little birds are everywhere."

## Implementation Status

| Feature | Status | Mode |
|---------|--------|------|
| Web Scraping | ✅ LIVE | Real URLs = real data |
| Pricing Extraction | ✅ LIVE | Regex patterns |
| Headline Extraction | ✅ LIVE | Content analysis |
| Sentiment Analysis | ⏳ Phase 2 | Template (Reddit API) |
| Trend Tracking | ⏳ Phase 2 | Template (Google Trends) |

## Author

Marketing HQ Team
