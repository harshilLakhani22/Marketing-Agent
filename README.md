# 🏰 Marketing HQ

**13 AI Agents Working Together to Run Your Marketing**

A multi-agent marketing system inspired by the Reddit post about Westeros-themed AI agents. Built with OpenClaw, PocketBase, and Python.

## 🎭 The Team

| Agent | Role | Personality |
|-------|------|-------------|
| 🐺 **Jon Snow** | Boss | Stoic coordinator, makes final decisions |
| 🍷 **Tyrion** | Content Writer | Witty, clever copywriter |
| 🕷️ **Varys** | Researcher | Discreet intelligence gatherer |
| 🐉 **Daenerys** | Strategist | Visionary campaign planner |
| ⚔️ **Arya** | Executor | Ships work, publishes content |
| 🦅 **Sansa** | Designer | Visual concepts, brand cohesion |
| 🗡️ **Sandor** | Critic | Brutally honest reviewer |
| 📚 **Sam** | Data Analyst | Metrics, forecasting |
| 🏹 **Bronn** | Growth Hacker | Unconventional tactics |
| ⚔️ **Brienne** | SEO Guardian | Search quality defender |
| 🔥 **Melisandre** | Oracle | Trend prediction |
| 🐍 **Petyr** | Partnerships | Network builder |

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│  POCKETBASE (Database)                  │
│  • tasks, comments, documents          │
│  • goals, agents, activity_logs        │
│  • notifications                       │
└─────────────────────────────────────────┘
                    │
    ┌───────────────┼───────────────┐
    ▼               ▼               ▼
┌────────┐    ┌────────┐     ┌──────────┐
│ Agents │───▶│  Core  │◀───│ Telegram │
│(13)    │    │Engine  │     │  Bot     │
└────────┘    └────────┘     └──────────┘
                    │
                    ▼
            ┌────────────┐
│  Scraper  │  (Bundled) │
│  • SERP   │  • Reddit  │
│  • Sites  │  • RSS     │
└───────────┴────────────┘
```

## 🔍 Built-in Scraper

Marketing HQ includes a **self-contained web scraper** in the `scraper/` folder. No external dependencies needed.

### Features
- **Web Scraping** - Static, stealth (anti-bot), and dynamic (JS) modes
- **SERP Scraping** - Google search results without API keys
- **Reddit Monitoring** - Track subreddits and discussions
- **RSS Parsing** - Feed aggregation
- **Competitor Analysis** - Website structure analysis

### Setup (Automatic)
The scraper is automatically installed when you run:
```bash
./setup.sh
```

### Manual Scraper Setup
```bash
python3 scraper/setup.py
```

### Usage in Agents
Agents like **Varys** (Researcher) and **Bronn** (Growth Hacker) automatically use the scraper:

```python
# Example: Fetch Google search results
from scraper.scraper import fetch_serp

serp = fetch_serp("best marketing tools", num_results=10)
for r in serp["results"]:
    print(f"{r['position']}. {r['title']}")

# Example: Analyze competitor
from scraper.scraper import analyze_competitor

analysis = analyze_competitor("https://competitor.com")
print(f"Title: {analysis['title']}")
print(f"Headings: {analysis['headings']}")

# Example: Monitor Reddit
from scraper.scraper import fetch_reddit

posts = fetch_reddit("marketing", sort="hot", limit=25)
```

See `scraper/README.md` for full documentation.

## 🚀 Quick Start

### Option A: With Postiz (Recommended for Multi-Platform Publishing)

**Step 1: Setup Postiz**
```bash
# Install Postiz (Docker)
docker run -d \
  --name postiz \
  -p 4200:4200 \
  -v postiz-data:/app/data \
  ghcr.io/gitroomhq/postiz-app:latest

# Or install manually:
# https://docs.postiz.com/installation
```

**Step 2: Configure Postiz**
1. Open http://localhost:4200
2. Create account & organization
3. Connect social platforms (Twitter, LinkedIn, Threads, Bluesky, etc.)
4. Get API key: Settings → API → Generate Key

**Step 3: Configure Marketing HQ**
```bash
export POSTIZ_URL="http://localhost:4200"
export POSTIZ_API_KEY="your_postiz_api_key"

# Optional: Telegram for notifications
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"
```

**Step 4: Run**
```bash
python3 main.py --run
```

### Option B: Without Postiz (Basic Setup)

```bash
cd marketing-hq
python3 main.py --setup
```

This will:
- Create Python virtual environment
- Install Python dependencies
- Download PocketBase
- Initialize database schema
- Create 13 agent records
- **Setup web scraper (self-contained)**

### 2. Configure Environment (Optional)

```bash
export TELEGRAM_BOT_TOKEN="your_bot_token"
export TELEGRAM_CHAT_ID="your_chat_id"
```

Get these from [@BotFather](https://t.me/botfather)

### 3. Start the System

```bash
# Terminal 1: Start database
./pocketbase serve

# Terminal 2: Run Marketing HQ
python3 main.py --run
```

## 📱 Telegram Commands

Once running, message your bot:

- `/status` - System dashboard
- `/tasks` - Tasks waiting for your review
- `/approve [task_id]` - Approve task
- `/reject [task_id] [reason]` - Reject with feedback
- `/blockers` - See stuck tasks
- `/agents` - Agent status

## 📱 Postiz Integration (Multi-Platform Publishing)

Marketing HQ integrates with **[Postiz](https://github.com/gitroomhq/postiz-app)** — an open-source social media scheduling platform — to enable Arya (the Executor) to publish to multiple platforms at once.

### Why Postiz?

| Without Postiz | With Postiz |
|----------------|-------------|
| Separate API keys for Twitter, LinkedIn, etc. | One API key for all platforms |
| Custom code for each platform | Universal posting via Postiz |
| Rate limits per platform | Centralized rate management |
| No scheduling | Built-in scheduling support |

### Supported Platforms

Via Postiz, Arya can publish to:
- 🐦 **Twitter/X** — Threads, tweets, replies
- 💼 **LinkedIn** — Posts, articles
- 🧵 **Threads** — Meta's Twitter competitor
- 🔵 **Bluesky** — Decentralized Twitter
- 📸 **Instagram** — Stories, posts
- 🎥 **TikTok** — Video scheduling
- 🎬 **YouTube** — Video uploads
- 💬 **Discord** — Channel posts
- 🐙 **GitHub** — Issues, PRs

### Setup Postiz

**Docker (Easiest):**
```bash
docker run -d \
  --name postiz \
  -p 4200:4200 \
  -v postiz-data:/app/data \
  -e MAIN_URL=http://localhost:4200 \
  -e JWT_SECRET=your-secret-key \
  -e DATABASE_URL=postgresql://postiz:postiz@localhost:5432/postiz \
  ghcr.io/gitroomhq/postiz-app:latest
```

**Manual Install:**
```bash
git clone https://github.com/gitroomhq/postiz-app.git
cd postiz-app
npm install
npm run build
cp .env.example .env
# Edit .env with your settings
npm start
```

### Connect Platforms

1. Open Postiz dashboard: `http://localhost:4200`
2. Go to **Settings** → **Integrations**
3. Connect each platform you want to use:
   - Twitter: OAuth authentication
   - LinkedIn: OAuth authentication
   - Others: Follow platform-specific instructions

### Get API Key

1. In Postiz: **Settings** → **API**
2. Click **Generate New Key**
3. Copy the key

### Configure Arya

Add to your `.env` or export:
```bash
export POSTIZ_URL="http://localhost:4200"
export POSTIZ_API_KEY="your_api_key_here"
```

### How Arya Uses Postiz

When Arya gets a publishing task:

```python
# Example: "Publish to Twitter and LinkedIn"
content = tyrion_wrote_this
platforms = ["twitter", "linkedin"]

# Arya sends to Postiz
postiz.post(content, platforms)

# Postiz handles:
# - Twitter: Thread formatting
# - LinkedIn: Professional tone
# - Scheduling if needed
# - Analytics tracking
```

### Testing Postiz Integration

```bash
# Test without real posting (dry run)
python3 -c "
from core.agent_workers import AryaWorker
arya = AryaWorker()
result = arya._post_via_postiz('Test post', ['twitter'])
print(result)
"
```

### Fallback Mode

If `POSTIZ_API_KEY` is not set, Arya runs in **simulation mode**:
- Returns success
- Logs what would be posted
- No actual posting

Perfect for testing Marketing HQ without connecting real accounts.

---

## 🔄 How It Works

### Without Postiz

### Workflow

1. **Goal Creation** (You)
   - Create a goal like "Grow Twitter presence"
   - Assign agents: Tyrion, Varys, Arya, Sandor
   - Set tasks per day: 3

2. **Task Creation** (Jon)
   - Every day, Jon analyzes goals
   - Creates 3 relevant tasks
   - Assigns to appropriate agents

3. **Work Execution** (Agents)
   - Agents pick up tasks every 10 minutes
   - Complete work, create documents
   - Move to peer_review

4. **Peer Review** (Team)
   - Sandor: Brutal honesty check
   - Daenerys: Strategic alignment
   - Brienne: SEO/quality check
   - Others as assigned

5. **Boss Review** (Jon)
   - Checks all approvals received
   - Promotes to review (human)

6. **Human Approval** (You)
   - Get Telegram notification
   - Review document
   - Approve or request changes

7. **Execution** (Arya)
   - Publishes/ships approved work
   - Marks done

## 🛠️ Components

### Core
- `core/scheduler.py` - Heartbeat orchestration
- `core/agent_workers.py` - Agent work sessions
- `core/jon_task_creator.py` - Task generation from goals
- `core/human_workflow.py` - Human approval system

### Agents
- `agents/[name]/SOUL.md` - Personality definitions

### Notifications
- `notifications/telegram_bot.py` - Telegram integration

### Database
- `database/init_schema.py` - PocketBase schema

## 📊 System Commands

```bash
# Setup everything
python3 main.py --setup

# Run full system
python3 main.py --run

# Run just scheduler
python3 main.py --scheduler

# Manually create tasks from goals
python3 main.py --jon

# Check for reviews to notify
python3 main.py --check-reviews

# System status
python3 main.py --status

# Test Telegram
python3 main.py --telegram-test
```

## ⚙️ Configuration

### Environment Variables

```bash
# Required
export POCKETBASE_URL="http://127.0.0.1:8090"

# Optional (for notifications)
export TELEGRAM_BOT_TOKEN="..."
export TELEGRAM_CHAT_ID="..."

# Optional (for AI features)
export ANTHROPIC_API_KEY="..."
export OPENAI_API_KEY="..."
```

### Admin Credentials

Default PocketBase admin:
- Email: `admin@marketing-hq.local`
- Password: `changeme123` (change this!)

## 🎯 Example Workflow

**Goal:** "Launch new product feature"

**Day 1:**
- Jon creates: "Research competitor features" → Varys
- Varys completes, Sandor approves
- Jon promotes to review
- **You approve**

**Day 2:**
- Jon creates: "Write launch blog post" → Tyrion
- Tyrion writes, Sandor critiques, Brienne SEO-checks
- **You approve**
- Arya publishes

**Day 3:**
- Jon creates: "Create Twitter thread" → Tyrion
- Tyrion writes, Daenerys strategizes
- **You approve**
- Arya schedules tweets

## 🚨 Troubleshooting

**PocketBase won't start:**
- Check port 8090 is free
- Try: `./pocketbase serve --http=127.0.0.1:8091`

**Agents not working:**
- Check PocketBase is running
- Verify admin credentials
- Check logs: `pb_data/logs/`

**Telegram not working:**
- Verify bot token
- Send `/start` to your bot first
- Check chat ID is correct

## 📈 Scaling

### Add More Agents
1. Create `agents/[name]/SOUL.md`
2. Add to `core/scheduler.py` AGENTS dict
3. Create worker in `core/agent_workers.py`

### Add Integrations
- Slack: `notifications/slack_bot.py`
- Email: `notifications/email.py`
- Webhooks: `notifications/webhooks.py`

### Custom Workflows
Modify `core/jon_task_creator.py` to generate different task types based on your needs.

## 📝 License

MIT - Use, modify, share freely.

## 🙏 Credits

Inspired by the Reddit post on r/automation about "13 AI agents from Westeros."

Built with:
- [OpenClaw](https://openclaw.ai) - Agent framework
- [PocketBase](https://pocketbase.io) - Database
- [Scrapling](https://github.com/daijro/scrapling) - Web scraping
