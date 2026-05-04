"""
Marketing HQ - Jon Snow Task Creation System
Boss agent creates tasks from goals automatically
"""

import os
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

PB_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")

def get_admin_token() -> str:
    """Get PocketBase admin token"""
    try:
        import requests
        r = requests.post(f"{PB_URL}/api/admins/auth-with-password", json={
            "identity": "admin@marketing-hq.local",
            "password": "changeme123"
        })
        if r.status_code == 200:
            return r.json()["token"]
    except:
        pass
    return None

def fetch_active_goals() -> list:
    """Fetch all active goals"""
    token = get_admin_token()
    if not token:
        return []
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(
            f"{PB_URL}/api/collections/goals/records",
            headers=headers,
            params={"filter": 'status="active"'}
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except Exception as e:
        print(f"❌ Error fetching goals: {e}")
    return []

def count_recent_tasks(goal_id: str, days: int = 1) -> int:
    """Count tasks created for this goal recently"""
    token = get_admin_token()
    if not token:
        return 0
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        since = (datetime.utcnow() - timedelta(days=days)).isoformat()
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'goal_id="{goal_id}" && created_at>="{since}"',
            }
        )
        if r.status_code == 200:
            return len(r.json().get("items", []))
    except:
        pass
    return 0

def fetch_recent_tasks(goal_id: str, limit: int = 10) -> list:
    """Fetch recent tasks for context"""
    token = get_admin_token()
    if not token:
        return []
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'goal_id="{goal_id}"',
                "sort": "-created",
                "limit": limit
            }
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except:
        pass
    return []

def generate_tasks_for_goal(goal: dict) -> list:
    """
    Generate new tasks based on goal.
    This is where Jon's strategic thinking happens.
    """
    goal_title = goal.get("title", "")
    goal_desc = goal.get("description", "")
    assigned_agents = goal.get("assigned_agents", [])
    tasks_per_day = goal.get("tasks_per_day", 3)
    
    # Get context
    recent_tasks = fetch_recent_tasks(goal.get("id"))
    recent_titles = [t.get("title", "") for t in recent_tasks]
    
    # Try LLM-based generation first
    if os.getenv("OPENROUTER_API_KEY"):
        try:
            llm_tasks = generate_tasks_with_llm(goal, recent_titles, tasks_per_day)
            if llm_tasks:
                return llm_tasks[:tasks_per_day]
        except Exception as e:
            print(f"⚠️  LLM task generation failed: {e}. Falling back to keyword mode.")
    
    # Fallback to keyword-based generation
    return generate_tasks_with_keywords(goal, assigned_agents, recent_titles, tasks_per_day)


def generate_tasks_with_llm(goal: dict, recent_titles: list, tasks_per_day: int) -> list:
    """Use OpenRouter LLM to intelligently generate tasks"""
    import requests
    import json
    
    api_key = os.getenv("OPENROUTER_API_KEY")
    model = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet")
    
    goal_title = goal.get("title", "")
    goal_desc = goal.get("description", "")
    
    prompt = f"""You are Jon Snow, the boss of a marketing team with 12 agents.

YOUR TEAM:
- varys: Researcher (competitor analysis, market intel)
- daenerys-targaryen: Strategist (campaign planning, positioning)
- tyrion-lannister: Content Writer (twitter, blogs, emails, landing pages)
- sansa-stark: Designer (design briefs, visual concepts)
- sandor-clegane: Critic (content review, brutal honesty)
- brienne-tarth: SEO Guardian (SEO optimization)
- arya-stark: Executor (publishes to social platforms)
- samwell-tarly: Data Analyst (metrics, forecasting)
- bronn: Growth Hacker (unconventional tactics, automation)
- melisandre: Oracle (trend forecasting)
- petyr-baelish: Partnerships (influencer outreach, collaborations)

GOAL TO ACHIEVE:
Title: {goal_title}
Description: {goal_desc}

RECENT TASKS ALREADY CREATED:
{chr(10).join(f"- {t}" for t in recent_titles[-5:]) if recent_titles else "None yet"}

Create {tasks_per_day} specific, actionable marketing tasks.

For each task provide:
1. title: Clear, specific task title
2. assigned_to: Which agent (from the list above)
3. reviewers: List of 1-2 agents who should review this work
4. description: Detailed instructions
5. priority: low, medium, high, or urgent

RESPOND ONLY AS JSON ARRAY:
[
  {{
    "title": "...",
    "assigned_to": "agent-name",
    "reviewers": ["reviewer1", "reviewer2"],
    "description": "...",
    "priority": "medium"
  }}
]

Think strategically. Assign tasks in logical order (research before content, strategy before execution)."""

    try:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7
            },
            timeout=30
        )
        
        if r.status_code == 200:
            content = r.json()["choices"][0]["message"]["content"]
            
            # Extract JSON from response
            # Handle cases where LLM wraps in markdown code blocks
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
            
            tasks = json.loads(content)
            
            # Validate tasks have required fields
            valid_tasks = []
            for task in tasks:
                if all(k in task for k in ["title", "assigned_to", "description"]):
                    # Ensure reviewers is a list
                    if "reviewers" not in task or not task["reviewers"]:
                        task["reviewers"] = ["sandor-clegane"]
                    # Ensure priority is set
                    if "priority" not in task:
                        task["priority"] = "medium"
                    valid_tasks.append(task)
            
            print(f"🧠 Jon (LLM mode): Generated {len(valid_tasks)} tasks")
            return valid_tasks
        else:
            print(f"⚠️  LLM API error: {r.status_code}")
            return []
            
    except json.JSONDecodeError as e:
        print(f"⚠️  Failed to parse LLM response: {e}")
        return []
    except Exception as e:
        print(f"⚠️  LLM generation error: {e}")
        return []


def generate_tasks_with_keywords(goal: dict, agents: list, recent_titles: list, tasks_per_day: int) -> list:
    """Fallback: Generate tasks using keyword matching"""
    goal_title = goal.get("title", "")
    goal_desc = goal.get("description", "")
    goal_lower = (goal_title + " " + goal_desc).lower()
    
    tasks = []
    
    # CONTENT GOAL: Twitter/social growth
    if any(k in goal_lower for k in ["twitter", "social", "content", "grow"]):
        tasks.extend(generate_content_tasks(goal, agents, recent_titles))
    
    # RESEARCH GOAL: Competitor/market intel
    elif any(k in goal_lower for k in ["research", "competitor", "market", "intel"]):
        tasks.extend(generate_research_tasks(goal, agents, recent_titles))
    
    # STRATEGY GOAL: Campaign planning
    elif any(k in goal_lower for k in ["strategy", "campaign", "positioning"]):
        tasks.extend(generate_strategy_tasks(goal, agents, recent_titles))
    
    # GENERIC: Mix of tasks
    else:
        tasks.extend(generate_mixed_tasks(goal, agents, recent_titles))
    
    print(f"📋 Jon (keyword mode): Generated {len(tasks[:tasks_per_day])} tasks")
    return tasks[:tasks_per_day]

def generate_content_tasks(goal: dict, agents: list, recent_titles: list) -> list:
    """Generate content creation tasks"""
    tasks = []
    goal_topic = goal.get("title", "marketing")
    
    # Assign to Tyrion (writer), review by Sandor/Daenerys
    content_types = [
        ("Twitter thread", "tyrion-lannister", ["sandor-clegane", "daenerys-targaryen"]),
        ("LinkedIn post", "tyrion-lannister", ["sandor-clegane"]),
        ("Blog article", "tyrion-lannister", ["daenerys-targaryen", "brienne-tarth"]),
        ("Email campaign", "tyrion-lannister", ["daenerys-targaryen"]),
    ]
    
    for content_type, assignee, reviewers in content_types:
        title = f"Create {content_type} about {goal_topic}"
        if title not in recent_titles:
            tasks.append({
                "title": title,
                "description": f"Create engaging {content_type} content that aligns with our goal: {goal.get('description', '')}. Focus on value, wit, and conversion.",
                "assigned_to": assignee,
                "reviewers": reviewers,
                "priority": goal.get("priority", "medium"),
            })
    
    # Add research task for Varys
    tasks.append({
        "title": f"Research trending topics for {goal_topic}",
        "description": f"Find what people are discussing related to {goal_topic}. Identify pain points, questions, and opportunities for content.",
        "assigned_to": "varys",
        "reviewers": ["daenerys-targaryen"],
        "priority": "medium",
    })
    
    return tasks

def generate_research_tasks(goal: dict, agents: list, recent_titles: list) -> list:
    """Generate research tasks"""
    tasks = []
    goal_topic = goal.get("title", "market")
    
    research_tasks = [
        {
            "title": f"Competitor analysis: {goal_topic}",
            "description": f"Research what competitors are doing in {goal_topic}. Find their strengths, weaknesses, and white space opportunities.",
            "assigned_to": "varys",
            "reviewers": ["daenerys-targaryen", "jon-snow"],
        },
        {
            "title": f"Customer sentiment analysis for {goal_topic}",
            "description": f"Mine Reddit, reviews, and social for what customers say about {goal_topic}. Extract pain points and verbatim quotes.",
            "assigned_to": "varys",
            "reviewers": ["tyrion-lannister"],
        },
        {
            "title": f"Market trends forecast: {goal_topic}",
            "description": f"Predict what's coming in {goal_topic}. Identify emerging trends before competitors.",
            "assigned_to": "melisandre",
            "reviewers": ["daenerys-targaryen"],
        },
    ]
    
    for task in research_tasks:
        if task["title"] not in recent_titles:
            tasks.append(task)
    
    return tasks

def generate_strategy_tasks(goal: dict, agents: list, recent_titles: list) -> list:
    """Generate strategy tasks"""
    tasks = []
    goal_topic = goal.get("title", "strategy")
    
    strategy_tasks = [
        {
            "title": f"Campaign strategy: {goal_topic}",
            "description": f"Develop comprehensive campaign strategy for {goal_topic}. Define messaging, channels, and success metrics.",
            "assigned_to": "daenerys-targaryen",
            "reviewers": ["jon-snow", "varys"],
        },
        {
            "title": f"Positioning analysis for {goal_topic}",
            "description": f"Define how we position against competitors in {goal_topic}. Find our unique angle.",
            "assigned_to": "daenerys-targaryen",
            "reviewers": ["sandor-clegane"],
        },
    ]
    
    for task in strategy_tasks:
        if task["title"] not in recent_titles:
            tasks.append(task)
    
    return tasks

def generate_mixed_tasks(goal: dict, agents: list, recent_titles: list) -> list:
    """Generate mixed tasks for generic goals"""
    tasks = []
    
    # One content task
    tasks.append({
        "title": f"Create marketing content for: {goal.get('title', '')}",
        "description": goal.get("description", "Create compelling marketing content"),
        "assigned_to": "tyrion-lannister",
        "reviewers": ["sandor-clegane", "daenerys-targaryen"],
        "priority": goal.get("priority", "medium"),
    })
    
    # One research task
    tasks.append({
        "title": f"Research: {goal.get('title', '')}",
        "description": f"Gather intelligence on {goal.get('title', '')}. Find opportunities and threats.",
        "assigned_to": "varys",
        "reviewers": ["daenerys-targaryen"],
        "priority": "medium",
    })
    
    # One growth task if Bronn is available
    if "bronn" in agents:
        tasks.append({
            "title": f"Growth hack opportunity: {goal.get('title', '')}",
            "description": f"Find unconventional, fast, cheap ways to advance: {goal.get('description', '')}",
            "assigned_to": "bronn",
            "reviewers": ["jon-snow"],
            "priority": "high",
        })
    
    return tasks

def create_task(task_data: dict, goal_id: str) -> bool:
    """Create a task in the database"""
    token = get_admin_token()
    if not token:
        return False
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        data = {
            "title": task_data["title"],
            "description": task_data["description"],
            "status": "backlog",  # Jon creates in backlog, human moves to todo
            "goal_id": goal_id,
            "assigned_to": task_data["assigned_to"],
            "reviewers": task_data.get("reviewers", []),
            "created_by": "jon-snow",
            "priority": task_data.get("priority", "medium"),
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
            "approvals": {},
        }
        
        r = requests.post(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            json=data
        )
        
        if r.status_code in [200, 201]:
            print(f"    ✅ Created task: {task_data['title'][:60]}...")
            return True
        else:
            print(f"    ❌ Failed to create task: {r.text}")
    except Exception as e:
        print(f"    ❌ Error creating task: {e}")
    
    return False

def jon_create_tasks_from_goals():
    """
    Jon's main function: analyze goals and create tasks.
    Run this on schedule (daily or multiple times per day).
    """
    print("\n🏰 Jon Snow: Creating tasks from goals...\n")
    
    goals = fetch_active_goals()
    if not goals:
        print("  No active goals found.")
        return 0
    
    print(f"  Found {len(goals)} active goals\n")
    
    total_created = 0
    
    for goal in goals:
        goal_title = goal.get("title", "Untitled")
        tasks_per_day = goal.get("tasks_per_day", 3)
        
        # Check how many tasks created recently
        recent_count = count_recent_tasks(goal.get("id"), days=1)
        
        if recent_count >= tasks_per_day:
            print(f"  ⏭️  '{goal_title}' - already has {recent_count} tasks today")
            continue
        
        needed = tasks_per_day - recent_count
        print(f"  📋 '{goal_title}' - creating {needed} tasks...")
        
        # Generate tasks
        tasks = generate_tasks_for_goal(goal)
        
        # Create each task
        for task in tasks[:needed]:
            if create_task(task, goal.get("id")):
                total_created += 1
    
    print(f"\n✅ Jon created {total_created} tasks total")
    return total_created

if __name__ == "__main__":
    # Test task creation
    count = jon_create_tasks_from_goals()
    print(f"\nTasks created: {count}")
