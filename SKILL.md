---
name: marketing-hq
description: Multi-agent marketing system with 13 AI agents (Jon Snow, Tyrion, Varys, etc.) for complete marketing automation. Use when the user wants to create marketing campaigns, content strategies, social media plans, competitor research, SEO optimization, or any marketing-related task. Triggers on phrases like "marketing campaign", "social media strategy", "content plan", "launch product", "promote my app", "marketing agents", "Westeros marketing", or any marketing-related request.
---

# Marketing HQ - Multi-Agent Marketing System

A complete marketing team of 13 AI agents working together to plan, create, and execute marketing campaigns.

## The Team

| Agent | Role | Specialty |
|-------|------|-----------|
| 🐺 **Jon Snow** | Boss | Campaign coordination, task assignment |
| 🍷 **Tyrion** | Content Writer | Copywriting, blog posts, social content |
| 🕷️ **Varys** | Researcher | Competitor analysis, market research |
| 🐉 **Daenerys** | Strategist | Campaign strategy, channel planning |
| ⚔️ **Arya** | Executor | Publishing, scheduling, deployment |
| 🎨 **Sansa** | Designer | Visual concepts, creative direction |
| 🛡️ **Sandor** | Critic | Quality review, constructive criticism |
| 📊 **Samwell** | Analyst | Data analysis, performance tracking |
| 🏹 **Bronn** | Growth Hacker | Viral tactics, unconventional growth |
| ⚔️ **Brienne** | SEO Guardian | SEO optimization, keyword research |
| 🔮 **Melisandre** | Oracle | Trend forecasting, predictions |
| 🎭 **Petyr** | Partnerships | Influencer outreach, collaborations |

## Quick Start

### Option 1: New Campaign

When user wants to market something:

```bash
# 1. Initialize campaign
python3 scripts/start-campaign.py --name "Campaign Name" --product "Product Description"

# 2. System will auto-assign agents and create workflow
```

### Option 2: Direct Agent Task

```bash
# Assign specific task to specific agent
python3 scripts/agent-task.py --agent varys --task "Research competitors for X"
python3 scripts/agent-task.py --agent tyrion --task "Write 5 tweets about Y"
```

## Workflow

### Phase 1: Discovery (Jon + Varys)
1. Jon creates campaign brief
2. Varys researches market, competitors, audience
3. Output: Research report + Campaign brief

### Phase 2: Strategy (Daenerys + Brienne)
1. Daenerys creates marketing strategy
2. Brienne optimizes for SEO/keywords
3. Output: Strategy document + SEO plan

### Phase 3: Creation (Tyrion + Sansa)
1. Tyrion writes all content (blogs, tweets, emails)
2. Sansa designs visual concepts
3. Output: Content calendar + Creative assets

### Phase 4: Review (Sandor + Samwell)
1. Sandor reviews for quality/issues
2. Samwell analyzes predicted performance
3. Output: Review report + Approval request

### Phase 5: Execution (Arya + Bronn)
1. Arya publishes content via Postiz
2. Bronn runs growth hacking tactics
3. Output: Published content + Growth metrics

### Phase 6: Monitor (Samwell + Melisandre)
1. Samwell tracks performance daily
2. Melisandre predicts trends, suggests adjustments
3. Output: Daily reports + Optimization suggestions

## Commands

### Start Marketing Campaign
```
marketing-hq campaign --name "DevFlow Launch" --product "Developer productivity tool" --budget 500 --timeline 30
```

### Agent Direct Commands
```
marketing-hq research --topic "competitor analysis"
marketing-hq content --type "twitter-thread" --topic "product launch"
marketing-hq seo --url "https://example.com"
marketing-hq design --brief "landing page for X"
marketing-hq growth --platform "reddit" --subreddit "startups"
```

### Check Campaign Status
```
marketing-hq status
marketing-hq report --campaign "Campaign Name"
marketing-hq approvals
```

## Human-in-the-Loop

Critical checkpoints require human approval:
- Campaign strategy (before creation)
- Content calendar (before publishing)
- Budget changes
- Partnership deals

Notifications sent via Telegram/Discord when approval needed.

## Requirements

See [references/setup.md](references/setup.md) for:
- Installation instructions
- Environment variables
- PocketBase setup
- Postiz integration
- Telegram bot setup

## File Structure

```
marketing-hq/
├── agents/          # Agent SOUL definitions
├── core/            # Engine (scheduler, workers)
├── scraper/         # Web scraping module
├── database/        # PocketBase integration
└── notifications/   # Telegram bot
```

## Integration with OpenClaw

This skill integrates Marketing HQ as an OpenClaw skill, allowing natural language invocation:

- "Create a marketing campaign for my app"
- "Research my competitors"
- "Write 10 tweets about AI tools"
- "Help me launch my product"
- "Create a content strategy"

The skill automatically:
1. Parses the request
2. Determines which agents to invoke
3. Creates appropriate tasks
4. Manages the workflow
5. Reports results

## Notes

- All agents communicate via PocketBase database
- Heartbeat every 10 minutes for task checking
- Self-contained scraper (no external dependencies)
- Cross-platform (Linux/Mac/Windows)
