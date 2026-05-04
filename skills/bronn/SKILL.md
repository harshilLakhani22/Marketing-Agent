# bronn

**Growth Hacker for Marketing HQ**

Bronn finds shortcuts and automation for growth. With Phase 1, he now provides real executable Python scripts for growth tactics, not just templates.

## Phase 1 Implementation: Real Automation Scripts

**WORKING PYTHON SCRIPTS** - Download, configure, run!

## Usage

### Create Growth Plan with Scripts

```yaml
# Get growth plan with real automation
- use bronn create_growth_plan:
    objective: "Generate 100 qualified leads"
    target_audience: "SaaS founders"
    platforms: ["reddit", "linkedin"]
```

### Generate Reddit Monitor - 3 Methods!

```yaml
# OPTION 1: RSS Feed (Easiest - No Setup)
- use bronn generate_reddit_monitor:
    method: "rss"
    keywords: ["ai agents", "automation"]
    subreddits: ["SaaS", "Entrepreneur"]

# OPTION 2: Old.Reddit Scraper (More Data)
- use bronn generate_reddit_monitor:
    method: "oldreddit"
    keywords: ["ai agents", "automation"]

# OPTION 3: Official Reddit API (Most Reliable)
- use bronn generate_reddit_monitor:
    method: "official"
    keywords: ["ai agents", "automation"]
```

### Get All Reddit Methods

```yaml
# Compare all 3 methods
- use bronn get_all_reddit_methods
```

## Tools

### create_growth_plan
Create comprehensive growth plan with scripts.

**Input:**
```json
{
  "objective": "Generate 100 qualified leads",
  "target_audience": "SaaS founders",
  "platforms": ["reddit", "linkedin", "twitter"]
}
```

**Output (With Scripts):**
```json
{
  "plan": "# Growth Hack Plan...",
  "mode": "with_automation",
  "scripts_included": true,
  "deliverables": [
    "Reddit monitoring scripts (3 options)",
    "Competitor analysis script",
    "Email finder script",
    "Outreach templates",
    "Tactical playbook"
  ]
}
```

### generate_reddit_monitor
Generate Reddit monitoring script - **3 methods available!**

**Input:**
```json
{
  "method": "rss",
  "keywords": ["ai agents", "automation"],
  "subreddits": ["SaaS", "Entrepreneur"],
  "webhook_url": "https://hooks.slack.com/..."
}
```

**Methods:**

| Method | Difficulty | Best For |
|--------|------------|----------|
| `"rss"` | Easiest | Quick start, no setup |
| `"oldreddit"` | Medium | Need engagement data |
| `"official"` | Hardest | Production, long-term |

**Output (RSS method):**
```json
{
  "script": "#!/usr/bin/env python3...",
  "filename": "reddit_monitor_rss.py",
  "description": "RSS Feed Monitor - No API key needed",
  "pros": ["No setup", "No rate limits", "Reliable"],
  "cons": ["Only titles", "No engagement data"],
  "setup_steps": ["1. pip install feedparser", "2. Run script"],
  "expected_results": "5-15 opportunities/day"
}
```

### get_all_reddit_methods
Compare all 3 Reddit monitoring methods.

**Output:**
```json
{
  "methods": {
    "rss": {
      "name": "RSS Feed Monitor",
      "difficulty": "Easiest",
      "setup_time": "2 minutes",
      "pros": ["No API key", "No rate limits"],
      "cons": ["Only titles"]
    },
    "oldreddit": {
      "name": "Old.Reddit Scraper",
      "difficulty": "Medium",
      "pros": ["See upvotes/scores", "More details"],
      "cons": ["Requires delays", "Can be blocked"]
    },
    "official": {
      "name": "Official Reddit API",
      "difficulty": "Hardest",
      "pros": ["Most reliable", "Full data"],
      "cons": ["Requires app registration", "Rate limited"]
    }
  },
  "recommendation": "Start with RSS (easiest), upgrade to Official API if needed"
}
```

### generate_email_finder
Generate email scraping script.

**Output:**
```json
{
  "script": "#!/usr/bin/env python3...",
  "filename": "email_finder.py",
  "usage": "python3 email_finder.py https://example.com",
  "expected_results": "3-10 emails per domain"
}
```

### get_outreach_template
Get proven outreach templates.

**Platforms:** linkedin, email, twitter

**Output:**
```json
{
  "platform": "linkedin",
  "template": "Hi {first_name},\n\nSaw your post...",
  "conversion_rate": "5-10%",
  "recommended_volume": "20 messages/day"
}
```

## Generated Scripts

### Reddit Monitoring - 3 Options

#### Option A: RSS Feed (`reddit_monitor_rss.py`)
- **Easiest** - No API key needed
- Uses Reddit RSS feeds
- Monitors post titles only
- **Expected:** 5-15 opportunities/day

#### Option B: Old.Reddit Scraper (`reddit_monitor_oldreddit.py`)
- **More Data** - See upvotes/scores
- Scrapes old.reddit.com
- Requires delays (be nice!)
- **Expected:** 5-15 opportunities/day with engagement data

#### Option C: Official Reddit API (`reddit_monitor_official.py`)
- **Most Reliable** - Official API
- Full post data (score, comments)
- Requires Reddit app setup
- **Expected:** 5-15 opportunities/day with full analytics

### Email Finder (`email_finder.py`)
- Scrapes domains for email addresses
- Filters false positives
- **Expected:** 3-10 emails per domain

## Tactics by Effort

### Easy (5 min setup - 1 hour/day)
| Tactic | Method | Time | ROI |
|--------|--------|------|-----|
| Reddit Monitoring | `rss` | 5 min setup | High |
| Twitter Engagement | manual | 30 min/day | Medium |
| LinkedIn Comments | manual | 30 min/day | High |
| Quora Answering | manual | 1 hour/day | Medium |

### Medium (10 min setup - 3 hours/week)
| Tactic | Method | Time | ROI |
|--------|--------|------|-----|
| Reddit Monitoring | `oldreddit` | 10 min setup | High |
| Content Repurposing | manual | 3 hours/week | High |
| Email Outreach | manual | 1 hour/day | Medium |
| Partnership Outreach | manual | 2 hours/week | High |

### Aggressive (20 min setup - Setup intensive)
| Tactic | Method | Risk | ROI |
|--------|--------|------|-----|
| Reddit Monitoring | `official` | Low | High |
| Comparison Pages | manual | Low | High |
| Review Generation | manual | Medium | High |

## Outreach Templates

### LinkedIn
```
Hi {first_name},

Saw your post about {topic}. Quick question—have you tried {solution}?

We built something that {benefit}. Not sure if it's relevant to your situation.

Either way, keep crushing it.
{your_name}
```
**Conversion:** 5-10%

### Email
```
Subject: Quick question about {topic}

Hi {first_name},

Noticed you're working on {topic} at {company}.

We recently helped {similar_company} achieve {result}.

Worth a brief conversation to see if it applies to you?
```
**Conversion:** 1-3%

## Implementation Status

| Feature | Status |
|---------|--------|
| Reddit Monitor (3 methods) | Complete |
| Email Finder Script | Complete |
| Competitor Scraper | Complete |
| Outreach Templates | Complete |
| Tactic Playbook | Complete |
| RSS Feed Integration | Complete |
| Old.Reddit Scraper | Complete |
| Official Reddit API | Complete |

## Agent Personality

- **Role:** Growth Hacker, Automation Expert
- **Style:** Mercenary, practical, "your call if you want to use them"
- **Quote:** "Found a few shortcuts. Some grey, some black. All effective."

## Author

Marketing HQ Team
