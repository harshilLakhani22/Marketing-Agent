# 📋 Marketing HQ — Full Audit Report
**Repo:** https://github.com/jaimil-creator/marketing-hq  
**Date:** 2026-03-24  
**Auditor:** Sarah (OpenClaw AI)  

---

## 🗂️ Current Folder Structure

```
marketing-hq/
├── SKILL.md                        ✅ Root skill entry point (valid)
├── skills.json                     ✅ Skills registry
├── skills/                         ⚠️ Only 9 of 12 agents have folders
│   ├── jon-snow/
│   │   ├── SKILL.md                ✅
│   │   └── agent.py                ✅
│   ├── tyrion-lannister/
│   │   ├── SKILL.md                ✅
│   │   └── agent.py                ✅
│   ├── varys/                      ✅
│   ├── sandor-clegane/             ✅
│   ├── brienne-tarth/              ✅
│   ├── arya-stark/                 ✅
│   ├── bronn/                      ✅
│   ├── samwell-tarly/              ✅
│   └── daenerys-targaryen/         ✅
│   ── sansa-stark/                 ❌ MISSING skill folder
│   ── melisandre/                  ❌ MISSING skill folder
│   ── petyr-baelish/               ❌ MISSING skill folder
│
├── agents/                         ⚠️ SOUL.md files in wrong location
│   ├── jon-snow/SOUL.md            ❌ Should be inside skills/jon-snow/
│   ├── tyrion-lannister/SOUL.md    ❌ Should be inside skills/tyrion-lannister/
│   ├── varys/SOUL.md               ❌ Should be inside skills/varys/
│   ├── daenerys-targaryen/SOUL.md  ❌
│   ├── arya-stark/SOUL.md          ❌
│   ├── brienne-tarth/SOUL.md       ❌ (listed as brienne-tarth)
│   ├── bronn/SOUL.md               ❌
│   ├── melisandre/SOUL.md          ❌
│   ├── petyr-baelish/SOUL.md       ❌
│   ├── samwell-tarly/SOUL.md       ❌
│   ├── sandor-clegane/SOUL.md      ❌
│   └── sansa-stark/SOUL.md         ❌
│
├── core/
│   ├── scheduler.py                ⚠️ Multiple issues (see below)
│   ├── agent_workers.py            ⚠️ Broken SOUL.md paths
│   ├── jon_task_creator.py         ⚠️ No real LLM / OpenClaw integration
│   └── human_workflow.py
├── database/
│   └── init_schema.py
├── notifications/
│   └── telegram_bot.py
├── scraper/
└── scripts/
```

---

## 🔴 Critical Issues (Must Fix)

---

### ISSUE 1 — SOUL.md Files Are in the Wrong Folder

**Severity:** 🔴 Critical  
**File:** All files in `agents/*/SOUL.md`

**Problem:**  
OpenClaw loads `SOUL.md` from INSIDE the skill folder (`skills/jon-snow/SOUL.md`). Currently all personality files live in a separate `agents/` directory. OpenClaw will never load them.

**Current (broken):**
```
agents/jon-snow/SOUL.md       ← OpenClaw can't find this
skills/jon-snow/SKILL.md      ← OpenClaw loads this
skills/jon-snow/agent.py
```

**Fix:**  
Move every `SOUL.md` from `agents/[name]/` into the matching `skills/[name]/`:

```bash
# Run this from repo root:
for agent in agents/*/; do
    name=$(basename "$agent")
    if [ -d "skills/$name" ]; then
        cp "$agent/SOUL.md" "skills/$name/SOUL.md"
        echo "Moved: $name"
    fi
done
```

After this, `agents/` folder is no longer needed (you can delete it or keep for reference).

---

### ISSUE 2 — 3 Agents Missing Skill Folders Entirely

**Severity:** 🔴 Critical  
**Missing:** `sansa-stark`, `melisandre`, `petyr-baelish`

**Problem:**  
These 3 agents exist in:
- `agents/sansa-stark/SOUL.md` ✅
- `agents/melisandre/SOUL.md` ✅  
- `agents/petyr-baelish/SOUL.md` ✅
- `skills.json` registry ❌ (sansa-stark listed but no folder)
- `core/scheduler.py` AGENTS dict ✅ (all 3 in heartbeat loop)

But they have **no `skills/` folder**, so they cannot be invoked as OpenClaw skills and the scheduler will error when calling `get_worker()` for them.

**Fix:**  
Create the missing skill folders. Minimum structure needed:

```
skills/sansa-stark/
├── SKILL.md      ← Define her tools (create_design_brief, visual_concepts)
├── SOUL.md       ← Copy from agents/sansa-stark/SOUL.md
└── agent.py      ← Implement SansaWorker class

skills/melisandre/
├── SKILL.md
├── SOUL.md
└── agent.py

skills/petyr-baelish/
├── SKILL.md
├── SOUL.md
└── agent.py
```

---

### ISSUE 3 — Jon Snow Is NOT a Real Head Agent

**Severity:** 🔴 Critical  
**Files:** `core/scheduler.py`, `skills/jon-snow/agent.py`

**Problem:**  
Jon is supposed to be the **boss** who commands other agents. But right now he's just one of 13 peers running the same heartbeat loop. He doesn't actually invoke/spawn any subagent — he just writes database records and waits for others to poll them.

**Current broken architecture:**
```
scheduler.py
    └── Flat loop: runs ALL 13 agents every 10 min at same level
         ├── jon-snow heartbeat     ← same level as everyone
         ├── tyrion heartbeat       ← not spawned BY Jon
         ├── varys heartbeat
         └── ...

Jon writes to PocketBase → agents poll it → no real orchestration
```

**Correct OpenClaw architecture:**
```
User Request
    └── jon-snow (SKILL.md entry point)
         └── Jon reads goal → decides what's needed
              ├── sessions_spawn("tyrion-lannister", task="Write Twitter thread about X")
              ├── sessions_spawn("varys", task="Research competitors for X")
              ├── waits for results
              ├── sessions_spawn("sandor-clegane", task="Review this content: ...")
              ├── sessions_spawn("brienne-tarth", task="SEO check this: ...")
              └── sessions_spawn("arya-stark", task="Publish to Twitter/LinkedIn")
```

**Fix:**  
Rewrite `skills/jon-snow/agent.py` to use `sessions_spawn()` for actual subagent invocation instead of just PocketBase task creation. Jon should orchestrate, not just log.

---

### ISSUE 4 — Hardcoded Relative SOUL.md Paths

**Severity:** 🔴 Critical  
**File:** `core/agent_workers.py`

**Problem:**  
Every `AgentWorker` subclass passes a hardcoded relative path to `SOUL.md`:

```python
# JonWorker in agent_workers.py — line ~150:
class JonWorker(AgentWorker):
    def __init__(self):
        super().__init__("jon-snow", "agents/jon-snow/SOUL.md")
        #                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #                             RELATIVE path — breaks unless run from repo root
        #                             Also WRONG folder — should be skills/jon-snow/SOUL.md
```

This breaks when called from any directory other than the repo root.

**Fix:**  
Use `Path(__file__)` to build absolute paths:

```python
# In agent_workers.py, update each worker class:
from pathlib import Path

class JonWorker(AgentWorker):
    def __init__(self):
        soul_path = Path(__file__).parent.parent / "skills" / "jon-snow" / "SOUL.md"
        super().__init__("jon-snow", str(soul_path))

class TyrionWorker(AgentWorker):
    def __init__(self):
        soul_path = Path(__file__).parent.parent / "skills" / "tyrion-lannister" / "SOUL.md"
        super().__init__("tyrion-lannister", str(soul_path))

# ... same pattern for all workers
```

---

## 🟡 Medium Issues (Should Fix)

---

### ISSUE 5 — Peer Review Filter Fetches ALL Tasks (Not Assigned Ones)

**Severity:** 🟡 Medium  
**File:** `core/scheduler.py` — `fetch_review_tasks()` function

**Problem:**  
```python
def fetch_review_tasks(agent_name: str) -> list:
    # ...
    r = requests.get(
        f"{PB_URL}/api/collections/tasks/records",
        params={
            "filter": 'status="peer_review"',  # ← NO agent filter!
        }
    )
```

This means **every agent reviews every task in peer_review**. Sandor reviews Varys's research, Daenerys reviews Arya's publish tasks, etc. This is wrong — only assigned reviewers should review a task.

**Fix:**  
Filter by the `reviewers` field:

```python
def fetch_review_tasks(agent_name: str) -> list:
    # ...
    r = requests.get(
        f"{PB_URL}/api/collections/tasks/records",
        params={
            # Only tasks where this agent is listed as a reviewer
            "filter": f'status="peer_review" && reviewers~"{agent_name}"',
        }
    )
```

> **Note:** PocketBase uses `~` for array/JSON contains queries.

---

### ISSUE 6 — Jon Task Creator Has No LLM / Real AI

**Severity:** 🟡 Medium  
**File:** `core/jon_task_creator.py`

**Problem:**  
Jon creates tasks using simple keyword matching (`if "twitter" in goal_lower`). There's no actual AI reasoning — just hardcoded `if/elif` chains. This means Jon can't handle nuanced goals or adapt dynamically.

```python
# Current — basic keyword matching:
if any(k in goal_lower for k in ["twitter", "social", "content", "grow"]):
    tasks.extend(generate_content_tasks(...))
elif any(k in goal_lower for k in ["research", "competitor"]):
    tasks.extend(generate_research_tasks(...))
```

**Fix:**  
Add an LLM call (via OpenRouter) for Jon to reason about goals and generate smart task lists:

```python
import requests

def jon_think_about_goal(goal: dict) -> list:
    """Use LLM to have Jon reason about what tasks to create."""
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return generate_mixed_tasks(goal, [], [])  # Fallback to keyword mode
    
    prompt = f"""You are Jon Snow, boss of a marketing team.
Goal: {goal['title']}
Description: {goal['description']}
Recent tasks already created: {recent_titles}

Create {goal.get('tasks_per_day', 3)} specific, actionable marketing tasks.
Assign each to: tyrion-lannister, varys, daenerys-targaryen, bronn, samwell-tarly, or arya-stark.
Reply as JSON array: [{{"title": "...", "assigned_to": "...", "reviewers": [...], "description": "..."}}]"""

    r = requests.post("https://openrouter.ai/api/v1/chat/completions", 
        headers={"Authorization": f"Bearer {api_key}"},
        json={"model": "anthropic/claude-3.5-sonnet", "messages": [{"role": "user", "content": prompt}]}
    )
    # Parse and return tasks
```

---

### ISSUE 7 — `skills.json` References `sansa-stark` Entry Point That Doesn't Exist

**Severity:** 🟡 Medium  
**File:** `skills.json`

**Problem:**  
```json
{
  "name": "sansa-stark",
  "entry_point": "skills/sansa-stark/agent.py",  // ← FILE DOESN'T EXIST
  ...
}
```

`sansa-stark` is listed in `skills.json` but has no folder in `skills/`. Same for `melisandre` and `petyr-baelish` which are in the scheduler but not in `skills.json` at all.

**Fix:**  
Either create the missing skill folders (see Issue 2) or temporarily comment out / remove the entries from `skills.json` until the skill folders are created. Also add `melisandre` and `petyr-baelish` to `skills.json` once their folders exist.

---

### ISSUE 8 — Default PocketBase Password Left as Plaintext Placeholder

**Severity:** 🟡 Medium  
**Files:** `core/scheduler.py`, `core/agent_workers.py`, `skills/jon-snow/agent.py`

**Problem:**  
```python
r = requests.post(f"{PB_URL}/api/admins/auth-with-password", json={
    "identity": "admin@marketing-hq.local",
    "password": "changeme123"   # ← Hardcoded! Will be committed to git
})
```

**Fix:**  
Use environment variable:

```python
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "admin@marketing-hq.local")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "changeme123")

r = requests.post(f"{PB_URL}/api/admins/auth-with-password", json={
    "identity": PB_ADMIN_EMAIL,
    "password": PB_ADMIN_PASSWORD
})
```

Add to `.env.example`:
```
PB_ADMIN_EMAIL=admin@marketing-hq.local
PB_ADMIN_PASSWORD=changeme123
```

---

## 🟢 Minor Issues (Nice to Fix)

---

### ISSUE 9 — Scheduler Offset Not Implemented

**Severity:** 🟢 Minor  
**File:** `core/scheduler.py`

**Problem:**  
```python
AGENTS = {
    "jon-snow":          {"interval": 10, "offset": 0},
    "tyrion-lannister":  {"interval": 10, "offset": 1},
    # ...
}

# In create_schedules():
schedule.every(interval).minutes.do(run_agent_heartbeat, agent_name)
# TODO: Implement offset by delaying first run  ← Never implemented!
```

All 13 agents fire simultaneously instead of staggered. Under load this will spike DB connections.

**Fix:**
```python
def create_schedules():
    for agent_name, config in AGENTS.items():
        interval = config["interval"]
        offset_minutes = config["offset"]
        
        # First run delayed by offset
        schedule.every(interval).minutes.do(
            run_agent_heartbeat, agent_name
        ).tag(agent_name)
        
        # Delay start using a one-shot job
        schedule.every(offset_minutes).minutes.do(
            lambda a=agent_name: run_agent_heartbeat(a)
        ).next_run  # Fire once then cancel
```

---

### ISSUE 10 — `get_worker()` Function Not Defined

**Severity:** 🟢 Minor  
**File:** `core/scheduler.py`

**Problem:**  
```python
from core.agent_workers import get_worker   # ← This function doesn't exist in agent_workers.py!

worker = get_worker(agent_name)
```

`agent_workers.py` defines individual worker classes (`JonWorker`, `TyrionWorker`, etc.) but there's no `get_worker(name)` factory function.

**Fix:**  
Add this to `core/agent_workers.py`:

```python
def get_worker(agent_name: str) -> AgentWorker:
    """Factory function: return correct worker for agent name."""
    workers = {
        "jon-snow":             JonWorker,
        "tyrion-lannister":     TyrionWorker,
        "varys":                VarysWorker,
        "sandor-clegane":       SandorWorker,
        "brienne-tarth":        BrienneWorker,
        "arya-stark":           AryaWorker,
        "daenerys-targaryen":   DaenerysWorker,
        "samwell-tarly":        SamwellWorker,
        "bronn":                BronnWorker,
        # Add sansa, melisandre, petyr once implemented
    }
    cls = workers.get(agent_name)
    return cls() if cls else None
```

---

## ✅ What's Already Good

| Item | Status |
|------|--------|
| Root `SKILL.md` with proper frontmatter | ✅ Correct |
| Each skill has its own `SKILL.md` | ✅ (for 9 of 12) |
| Tyrion uses OpenRouter for real LLM content | ✅ Implemented |
| Varys uses real web scraper | ✅ Implemented |
| Sandor review logic (keyword-based) | ✅ Works |
| Brienne SEO review logic | ✅ Works |
| PocketBase schema defined | ✅ in `database/init_schema.py` |
| Telegram notifications | ✅ in `notifications/telegram_bot.py` |
| `.env.example` provided | ✅ Exists |
| `skills.json` registry | ✅ Exists (minor gaps) |
| `OPENCLAW_INTEGRATION.md` docs | ✅ Good documentation |

---

## 📌 Fix Priority Order

| Priority | Issue | Effort |
|----------|-------|--------|
| 🔴 1 | Move SOUL.md into skill folders (Issue 1) | 10 min (shell script) |
| 🔴 2 | Fix hardcoded relative SOUL paths (Issue 4) | 30 min |
| 🔴 3 | Create missing skill folders: sansa, melisandre, petyr (Issue 2) | 1-2 hours |
| 🔴 4 | Fix peer review filter (Issue 5) | 5 min |
| 🔴 5 | Add `get_worker()` factory function (Issue 10) | 15 min |
| 🟡 6 | Move PocketBase credentials to env vars (Issue 8) | 15 min |
| 🟡 7 | Fix `skills.json` missing entries (Issue 7) | 10 min |
| 🟡 8 | Add LLM reasoning to Jon task creator (Issue 6) | 2-3 hours |
| 🟢 9 | Implement scheduler stagger offset (Issue 9) | 30 min |
| 🟢 10 | Redesign Jon as true head agent with sessions_spawn (Issue 3) | 1-2 days |

---

## 📐 Final Proper Folder Structure

This is exactly how the repo should look after all fixes are applied.

```
marketing-hq/
│
├── SKILL.md                          ← Root OpenClaw entry point (unchanged)
│                                        Describes the whole system + all agents
│
├── skills.json                       ← Registry of all 12 agent skills (update to add missing 3)
│
├── skills/                           ← One folder per agent. Each is a self-contained OpenClaw skill.
│   │
│   ├── jon-snow/                     ← 🐺 BOSS — Head agent, orchestrates all others
│   │   ├── SKILL.md                  ← Defines tools: create_task, promote_task, check_approvals
│   │   ├── SOUL.md                   ← Personality: stoic, duty-bound, commands the team
│   │   └── agent.py                  ← REWRITE: use sessions_spawn() to invoke subagents
│   │
│   ├── tyrion-lannister/             ← 🍷 WRITER — Content creation via OpenRouter LLM
│   │   ├── SKILL.md                  ← Tools: write_twitter_thread, write_blog_post, write_email
│   │   ├── SOUL.md                   ← Personality: witty, contrarian, value-first copywriter
│   │   └── agent.py                  ← LLM-powered (OpenRouter) ✅ already works
│   │
│   ├── varys/                        ← 🕷️ RESEARCHER — Competitor & market intel
│   │   ├── SKILL.md                  ← Tools: research_competitors, analyze_sentiment, track_trends
│   │   ├── SOUL.md                   ← Personality: discreet, data-driven, no opinions just facts
│   │   └── agent.py                  ← Web scraper powered ✅ already works
│   │
│   ├── daenerys-targaryen/           ← 🐉 STRATEGIST — Campaign planning & positioning
│   │   ├── SKILL.md                  ← Tools: create_strategy, plan_campaign
│   │   ├── SOUL.md                   ← Personality: visionary, bold, big-picture thinker
│   │   └── agent.py
│   │
│   ├── sandor-clegane/               ← 🗡️ CRITIC — Brutal honest quality review
│   │   ├── SKILL.md                  ← Tools: review_content, critique_copy
│   │   ├── SOUL.md                   ← Personality: harsh, no-nonsense, hates buzzwords
│   │   └── agent.py                  ← Keyword-based review logic ✅ works
│   │
│   ├── brienne-tarth/                ← ⚔️ SEO GUARDIAN — Content quality & SEO
│   │   ├── SKILL.md                  ← Tools: check_seo, optimize_content
│   │   ├── SOUL.md                   ← Personality: principled, standards-driven, by the book
│   │   └── agent.py                  ← SEO check logic ✅ works
│   │
│   ├── arya-stark/                   ← ⚔️ EXECUTOR — Publishes content via Postiz
│   │   ├── SKILL.md                  ← Tools: publish_to_twitter, publish_multi_platform
│   │   ├── SOUL.md                   ← Personality: swift, silent, gets it done
│   │   └── agent.py                  ← Postiz integration ✅ works
│   │
│   ├── samwell-tarly/                ← 📚 ANALYST — Data, metrics, forecasting
│   │   ├── SKILL.md                  ← Tools: generate_forecast, analyze_metrics
│   │   ├── SOUL.md                   ← Personality: careful, thorough, loves data
│   │   └── agent.py
│   │
│   ├── bronn/                        ← 🏹 GROWTH HACKER — Unconventional tactics
│   │   ├── SKILL.md                  ← Tools: growth_hack_plan, automation_scripts
│   │   ├── SOUL.md                   ← Personality: mercenary, creative, fast & cheap wins
│   │   └── agent.py
│   │
│   ├── sansa-stark/                  ← 🦅 DESIGNER — Visual concepts & brand (CREATE THIS)
│   │   ├── SKILL.md                  ← Tools: create_design_brief, visual_concepts
│   │   ├── SOUL.md                   ← Move from agents/sansa-stark/SOUL.md
│   │   └── agent.py                  ← Implement SansaWorker class
│   │
│   ├── melisandre/                   ← 🔮 ORACLE — Trend forecasting (CREATE THIS)
│   │   ├── SKILL.md                  ← Tools: predict_trends, forecast_virality
│   │   ├── SOUL.md                   ← Move from agents/melisandre/SOUL.md
│   │   └── agent.py                  ← Implement MelisandreWorker class
│   │
│   └── petyr-baelish/               ← 🎭 PARTNERSHIPS — Influencer & collab outreach (CREATE THIS)
│       ├── SKILL.md                  ← Tools: find_influencers, draft_outreach
│       ├── SOUL.md                   ← Move from agents/petyr-baelish/SOUL.md
│       └── agent.py                  ← Implement PetyrWorker class
│
├── core/                             ← Python engine (scheduler + workers + Jon's brain)
│   ├── scheduler.py                  ← FIX: peer review filter + stagger offset + get_worker import
│   ├── agent_workers.py              ← FIX: absolute SOUL paths + add get_worker() factory function
│   ├── jon_task_creator.py           ← FIX: replace keyword matching with OpenRouter LLM reasoning
│   └── human_workflow.py             ← FIX: move hardcoded PB password to env var (already good otherwise)
│
├── database/
│   └── init_schema.py                ← PocketBase schema setup (unchanged)
│
├── notifications/
│   └── telegram_bot.py               ← Telegram bot for human approval flow (unchanged)
│
├── scraper/                          ← Built-in web scraper for Varys (unchanged)
│   ├── scraper.py
│   ├── setup.py
│   └── README.md
│
├── scripts/                          ← Utility scripts
│   ├── agent-task.py                 ← Run a single agent task manually
│   ├── start-campaign.sh             ← Quick campaign starter
│   └── reddit_monitor_*.py           ← Reddit monitoring scripts
│
├── references/
│   └── setup.md                      ← Full setup instructions
│
├── .env.example                      ← Template for all env vars (add PB_ADMIN_PASSWORD here)
├── requirements.txt
├── setup.sh
├── main.py                           ← Entry point (unchanged)
├── skills.json                       ← Update: add melisandre + petyr-baelish entries
├── AUDIT_REPORT.md                   ← This file
└── README.md
```

---

## 🔄 How the Flow Should Work (After Fixes)

```
User: "Create a marketing campaign for my app"
         │
         ▼
    jon-snow (SKILL.md entry point)
    Jon reads SOUL.md → becomes the boss
         │
         ├──► sessions_spawn(varys)
         │         └── Varys researches competitors, returns findings
         │
         ├──► sessions_spawn(daenerys-targaryen)
         │         └── Daenerys creates campaign strategy from research
         │
         ├──► sessions_spawn(tyrion-lannister)
         │         └── Tyrion writes content (tweets, blog, email)
         │
         ├──► sessions_spawn(sansa-stark)
         │         └── Sansa creates design brief
         │
         ├──► sessions_spawn(sandor-clegane)
         │         └── Sandor brutally reviews all content
         │
         ├──► sessions_spawn(brienne-tarth)
         │         └── Brienne SEO-checks content
         │
         ├──► [Jon waits for all approvals]
         │
         ├──► Jon notifies human via Telegram: "Ready for your review"
         │
         ├──► Human approves via /approve command
         │
         └──► sessions_spawn(arya-stark)
                   └── Arya publishes to Twitter/LinkedIn via Postiz
```

---

## 📝 File-by-File: What Each File Does

### `SKILL.md` (root)
The **OpenClaw entry point** for the whole system. Describes marketing-hq as one big skill that OpenClaw can load. Contains the list of all 12 agents, usage examples, and workflow description.

### `skills.json`
Machine-readable registry of all agent skills. Used by OpenClaw to discover and load agents. Each entry maps an agent name to its `entry_point`, `tools`, and `dependencies`.

### `skills/[agent]/SKILL.md`
Each agent's individual skill definition. Tells OpenClaw what tools that agent exposes, how to call them, and what they return. This is what gets loaded when you call `use tyrion-lannister`.

### `skills/[agent]/SOUL.md`
The agent's **personality file**. OpenClaw injects this as the system prompt when that agent runs. This is how Tyrion becomes witty, Sandor becomes brutal, Jon becomes stoic. **Must live inside the skill folder** (not in `agents/`).

### `skills/[agent]/agent.py`
The actual Python implementation. Contains the worker class and tool functions. For Jon: orchestration logic. For Tyrion: OpenRouter LLM calls. For Varys: web scraping. For Arya: Postiz API calls.

### `core/scheduler.py`
Heartbeat clock that fires every 10 minutes. Loops through all agents, checks PocketBase for pending tasks, and calls each agent's worker. Like a cron job but for agents.

### `core/agent_workers.py`
One Python class per agent (`JonWorker`, `TyrionWorker`, etc.). Contains the `work_on_task()` method that does the actual work. Also needs a `get_worker(name)` factory function to be added.

### `core/jon_task_creator.py`
Jon's goal-to-task brain. Reads active goals from PocketBase and generates daily task lists. Assigns each task to the right agent. Needs OpenRouter LLM to replace the basic keyword matching.

### `core/human_workflow.py`
Your Telegram control panel. Registers `/status`, `/tasks`, `/approve`, `/reject`, `/blockers`, `/agents` commands. Notifies you when work is ready for review. Handles your approval/rejection responses.

### `database/init_schema.py`
One-time setup script. Creates all the PocketBase collections: `tasks`, `comments`, `documents`, `goals`, `agents`, `activity_logs`, `notifications`.

### `notifications/telegram_bot.py`
Telegram bot wrapper. Used by `human_workflow.py` to send/receive messages. Handles bot token, chat ID, and message formatting.

### `scraper/scraper.py`
Built-in web scraper used by Varys. Supports static pages, JS-rendered pages (dynamic mode), Google SERP results, Reddit monitoring, and competitor analysis. No external API needed.

### `main.py`
CLI entry point. Accepts flags: `--setup`, `--run`, `--scheduler`, `--jon`, `--check-reviews`, `--status`, `--telegram-test`.

---

---

## 🗑️ What's Extra / Not Needed

These files exist in the repo but serve no purpose in production and should be cleaned up.

---

### ❌ DELETE — `fix_syntax.py` (root)

**Why it exists:** A one-time emergency script someone ran to patch a broken `agent_workers.py` mid-development.  
**Why delete it:** It's already been run. It hardcodes an absolute path (`/root/.openclaw/workspace/...`) that won't work on anyone else's machine. Keeping it will confuse contributors.

```bash
git rm fix_syntax.py
```

---

### ❌ DELETE — `json` (root, no extension)

**Why it exists:** Looks like someone accidentally committed a raw JSON dump to the root with no filename.  
**Why delete it:** It's an empty/stray file with no name and no purpose. Clutter.

```bash
git rm json
```

---

### ❌ DELETE — `agents/` folder (entire folder)

**Why it exists:** Was meant to hold agent personalities. Created before the `skills/` folder structure was adopted.  
**Why delete it:** Once you move all `SOUL.md` files into `skills/[name]/SOUL.md` (Issue 1), this folder is 100% redundant. Having both confuses anyone reading the codebase — they don't know which SOUL.md is the "real" one.

```bash
# First: copy all SOUL.md files to their skill folders
for agent in agents/*/; do
    name=$(basename "$agent")
    if [ -d "skills/$name" ]; then
        cp "$agent/SOUL.md" "skills/$name/SOUL.md"
    fi
done

# Then: delete the agents/ folder
git rm -r agents/
```

---

### ⚠️ MERGE THEN DELETE — `PHASE1_SUMMARY.md`

**Why it exists:** Internal dev progress notes from March 20, 2026 tracking which agents were upgraded.  
**Why it's not needed:** It's a dev diary entry, not documentation. The info ("7 agents upgraded, OpenRouter integrated") belongs in `FUTURE_IMPROVEMENTS.md` or a `CHANGELOG.md`, not as a standalone file.  
**Action:** Extract anything useful into `README.md` or `FUTURE_IMPROVEMENTS.md`, then delete.

```bash
git rm PHASE1_SUMMARY.md
```

---

### ⚠️ MERGE THEN DELETE — `SCRAPER_INTEGRATION.md`

**Why it exists:** Notes from when the built-in scraper was added to replace an external dependency.  
**Why it's not needed:** The scraper already has `scraper/README.md` which is the right place for this info. Two docs for the same feature = confusion.  
**Action:** Merge any unique content into `scraper/README.md`, then delete.

```bash
git rm SCRAPER_INTEGRATION.md
```

---

### ⚠️ MERGE THEN DELETE — `OPENCLAW_INTEGRATION.md`

**Why it exists:** A guide for how to install Marketing HQ skills into OpenClaw.  
**Why it's not needed:** This is already covered (better) in `README.md` and `references/setup.md`. Three docs saying the same setup steps = maintenance nightmare.  
**Action:** Merge any unique content into `references/setup.md`, then delete.

```bash
git rm OPENCLAW_INTEGRATION.md
```

---

### ⚠️ CONSOLIDATE — `scripts/reddit_monitor_*.py` (3 files → 1)

**Why they exist:** Three different attempts at Reddit monitoring — one using official API, one using old.reddit, one using RSS.  
**Why they're redundant:** All 3 do the same thing (monitor Reddit for keywords). This is also already inside `scraper/scraper.py` via `fetch_reddit()`. Three standalone scripts + one scraper method = 4 implementations of the same feature.  
**Action:** Pick one approach (RSS version works without API keys, best choice), move it to `scraper/` or delete all 3 since `scraper.py` already handles it.

```
Keep:   scraper/scraper.py → fetch_reddit()   (already built-in)
Delete: scripts/reddit_monitor_official.py
Delete: scripts/reddit_monitor_oldreddit.py
Delete: scripts/reddit_monitor_rss.py
```

---

### 📦 MOVE — `test_*.py` files (3 test files at root)

**Why they exist:** `test_end_to_end.py`, `test_full_workflow.py`, `test_scraper.py` — all test scripts.  
**Why they're messy:** They're dumped at the repo root. This clutters the root and makes the project look unorganized.  
**Action:** Move them to a `tests/` folder.

```bash
mkdir -p tests/
git mv test_end_to_end.py tests/
git mv test_full_workflow.py tests/
git mv test_scraper.py tests/
```

---

### 📦 KEEP BUT RENAME — `FUTURE_IMPROVEMENTS.md`

**Why it exists:** Roadmap / wishlist for future features.  
**Why keep it:** Useful for contributors to understand what's planned.  
**Suggestion:** Rename to `ROADMAP.md` — more standard convention.

```bash
git mv FUTURE_IMPROVEMENTS.md ROADMAP.md
```

---

## ✅ Clean Repo Summary

After cleanup, the root of the repo should look like this (clean, no clutter):

```
marketing-hq/
├── SKILL.md              ← OpenClaw entry point
├── skills.json           ← Agent registry
├── skills/               ← All 12 agents (self-contained)
├── core/                 ← Engine (scheduler, workers, Jon's brain)
├── database/             ← PocketBase schema
├── notifications/        ← Telegram bot
├── scraper/              ← Built-in web scraper
├── scripts/
│   ├── agent-task.py     ← Keep
│   └── start-campaign.sh ← Keep
├── tests/                ← Moved here (was at root)
│   ├── test_end_to_end.py
│   ├── test_full_workflow.py
│   └── test_scraper.py
├── references/
│   └── setup.md
├── .env.example
├── requirements.txt
├── setup.sh
├── main.py
├── AUDIT_REPORT.md
├── ROADMAP.md            ← Renamed from FUTURE_IMPROVEMENTS.md
└── README.md
```

**Deleted:** `fix_syntax.py`, `json`, `agents/`, `PHASE1_SUMMARY.md`, `SCRAPER_INTEGRATION.md`, `OPENCLAW_INTEGRATION.md`, `scripts/reddit_monitor_*.py` (×3)

---

*Report generated by Sarah (OpenClaw AI) — 2026-03-24*
