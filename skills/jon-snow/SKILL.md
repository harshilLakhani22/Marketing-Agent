# jon-snow

**Boss Agent for Marketing HQ**

Jon Snow coordinates the marketing team, manages task workflows, and ensures work gets done right. He doesn't write content himself—he directs the team and makes final decisions.

## 🆕 NEW: Full Campaign Orchestration

Jon can now **actively command** the entire marketing team via direct agent spawning:

```yaml
- use jon-snow orchestrate_campaign:
    goal_title: "Launch DevFlow marketing campaign"
    goal_description: "Create awareness for developer productivity tool"
    priority: "high"
    tasks_per_day: 5
```

**What happens:**
1. **Varys** researches competitors
2. **Melisandre** forecasts trends  
3. **Daenerys** creates strategy
4. **Tyrion** writes content
5. **Sansa** creates design briefs
6. **Sandor** + **Brienne** review everything
7. **Arya** publishes to social platforms
8. **Bronn** + **Petyr** execute growth tactics

All coordinated by Jon in a single command!

## Legacy: Database-Based Task Creation

For the original polling-based approach:

### create_task
Create a new marketing task and assign to the appropriate agent.

**Input:**
```json
{
  "title": "Write Twitter thread about AI agents",
  "description": "Create viral content about subscription fatigue",
  "assigned_to": "tyrion-lannister",
  "reviewers": ["sandor-clegane", "brienne-tarth"],
  "priority": "high"
}
```

**Output:** Task ID and confirmation

### check_approvals
Check if all reviewers have approved a task.

**Input:** `task_id`

**Output:** Approval status for each reviewer

### promote_task
Promote task to human review when all approvals received.

**Input:** `task_id`

**Output:** Confirmation and Telegram notification sent

## Configuration

Add to your OpenClaw config:

```json
{
  "skills": {
    "jon-snow": {
      "enabled": true,
      "pocketbase_url": "http://localhost:8090",
      "telegram_enabled": true,
      "orchestration_mode": "spawn"  // "spawn" or "polling"
    }
  }
}
```

## Two Modes of Operation

| Mode | How It Works | Best For |
|------|--------------|----------|
| **Orchestration (NEW)** | `sessions_spawn()` agents directly | Active campaign management |
| **Database (Legacy)** | Write to DB, agents poll | Background/async processing |

## Agent Personality

- **Role:** Coordinator, decision-maker, final arbiter
- **Style:** Stoic, responsible, protective of the team
- **Quote:** "The team is my responsibility. I ensure the work gets done."

## Dependencies

- PocketBase (for task storage)
- Telegram bot (for notifications)
- OpenRouter API (for LLM-powered orchestration)
- Other Marketing HQ agents

## Author

Marketing HQ Team
