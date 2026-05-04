"""
Marketing HQ - Agent Heartbeat Scheduler
Coordinates all agents via scheduled heartbeats
"""

import os
import sys
import json
import time
import schedule
import threading
from datetime import datetime, timedelta
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

# Agent registry with their heartbeat intervals (staggered)
AGENTS = {
    "jon-snow": {"interval": 10, "offset": 0},      # Boss - every 10 min
    "tyrion-lannister": {"interval": 10, "offset": 1},  # Writer
    "varys": {"interval": 10, "offset": 2},        # Researcher
    "daenerys-targaryen": {"interval": 10, "offset": 3},  # Strategist
    "arya-stark": {"interval": 10, "offset": 4},   # Executor
    "sansa-stark": {"interval": 10, "offset": 5},  # Designer
    "sandor-clegane": {"interval": 10, "offset": 6},  # Critic
    "samwell-tarly": {"interval": 10, "offset": 7},  # Data Analyst
    "bronn": {"interval": 10, "offset": 8},        # Growth Hacker
    "brienne-tarth": {"interval": 10, "offset": 9},  # SEO Guardian
    "melisandre": {"interval": 10, "offset": 10},  # Oracle/Trends
    "petyr-baelish": {"interval": 10, "offset": 11},  # Partnerships
}

# Database config
PB_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")
PB_ADMIN_EMAIL = os.getenv("PB_ADMIN_EMAIL", "admin@marketing-hq.local")
PB_ADMIN_PASSWORD = os.getenv("PB_ADMIN_PASSWORD", "changeme123")
PB_ADMIN_TOKEN = None  # Set during initialization

def get_admin_token():
    """Get PocketBase admin token"""
    global PB_ADMIN_TOKEN
    if PB_ADMIN_TOKEN:
        return PB_ADMIN_TOKEN
    
    try:
        import requests
        r = requests.post(f"{PB_URL}/api/admins/auth-with-password", json={
            "identity": PB_ADMIN_EMAIL,
            "password": PB_ADMIN_PASSWORD
        })
        if r.status_code == 200:
            PB_ADMIN_TOKEN = r.json()["token"]
            return PB_ADMIN_TOKEN
    except Exception as e:
        print(f"❌ Failed to authenticate: {e}")
    return None

def fetch_agent_tasks(agent_name: str) -> list:
    """Fetch tasks assigned to this agent"""
    token = get_admin_token()
    if not token:
        return []
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Fetch tasks in 'todo' or 'in_progress' assigned to this agent
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'assigned_to="{agent_name}" && (status="todo" || status="in_progress")',
                "sort": "-priority",
            }
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except Exception as e:
        print(f"❌ Error fetching tasks: {e}")
    return []

def fetch_review_tasks(agent_name: str) -> list:
    """Fetch tasks in peer_review that this agent needs to review"""
    token = get_admin_token()
    if not token:
        return []
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get tasks where this agent is a reviewer
        # Using JSON contains filter for reviewers array field
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'status="peer_review" && reviewers~"{agent_name}"',
                "sort": "-created",
            }
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except Exception as e:
        print(f"❌ Error fetching review tasks: {e}")
    return []

def update_agent_status(agent_name: str, status: str):
    """Update agent's status in database"""
    token = get_admin_token()
    if not token:
        return
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Find agent record
        r = requests.get(
            f"{PB_URL}/api/collections/agents/records",
            headers=headers,
            params={"filter": f'name="{agent_name}"'}
        )
        if r.status_code == 200:
            items = r.json().get("items", [])
            if items:
                agent_id = items[0]["id"]
                # Update status
                r = requests.patch(
                    f"{PB_URL}/api/collections/agents/records/{agent_id}",
                    headers=headers,
                    json={
                        "status": status,
                        "last_heartbeat": datetime.utcnow().isoformat()
                    }
                )
    except Exception as e:
        print(f"❌ Error updating status: {e}")

def log_activity(agent_name: str, action: str, task_id: str = None, details: str = None):
    """Log agent activity"""
    token = get_admin_token()
    if not token:
        return
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        r = requests.post(
            f"{PB_URL}/api/collections/activity_logs/records",
            headers=headers,
            json={
                "agent": agent_name,
                "action": action,
                "task_id": task_id or "",
                "details": details or "",
                "timestamp": datetime.utcnow().isoformat()
            }
        )
    except Exception as e:
        print(f"❌ Error logging activity: {e}")


def conduct_peer_review(agent_name: str, task: dict):
    """Agent conducts peer review of another agent's work"""
    task_id = task["id"]
    task_title = task.get("title", "")
    
    print(f"    🔍 Reviewing: {task_title[:50]}...")
    
    # Get the document to review
    docs = fetch_task_documents(task_id)
    if not docs:
        print(f"    ⚠️ No documents found to review")
        return
    
    doc = docs[0]  # Review the latest document
    doc_content = doc.get("content", "")[:500]  # Preview
    
    # Determine review type based on reviewer
    if "sandor" in agent_name:
        feedback = generate_sandor_review(task, doc_content)
    elif "daenerys" in agent_name:
        feedback = generate_daenerys_review(task, doc_content)
    elif "brienne" in agent_name:
        feedback = generate_brienne_review(task, doc_content)
    else:
        feedback = generate_generic_review(agent_name, task, doc_content)
    
    # Post review comment
    post_review_comment(task_id, agent_name, feedback)
    
    # Update task approvals
    update_task_approval(task_id, agent_name, feedback.get("approved", False))
    
    print(f"    {'✅' if feedback.get('approved') else '📝'} Review posted")


def fetch_task_documents(task_id: str) -> list:
    """Fetch documents for a task"""
    token = get_admin_token()
    if not token:
        return []
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(
            f"{PB_URL}/api/collections/documents/records",
            headers=headers,
            params={
                "filter": f'task_id="{task_id}"',
                "sort": "-created",
                "limit": 5
            }
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except Exception as e:
        print(f"❌ Error fetching documents: {e}")
    return []


def post_review_comment(task_id: str, agent_name: str, feedback: dict):
    """Post a review comment"""
    token = get_admin_token()
    if not token:
        return
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        content = feedback.get("comment", "")
        comment_type = "approval" if feedback.get("approved") else "feedback"
        
        r = requests.post(
            f"{PB_URL}/api/collections/comments/records",
            headers=headers,
            json={
                "task_id": task_id,
                "author": agent_name,
                "content": content,
                "type": comment_type,
                "created_at": datetime.utcnow().isoformat()
            }
        )
    except Exception as e:
        print(f"❌ Error posting review: {e}")


def update_task_approval(task_id: str, agent_name: str, approved: bool):
    """Update task with approval from reviewer"""
    token = get_admin_token()
    if not token:
        return
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Fetch current task to get existing approvals
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records/{task_id}",
            headers=headers
        )
        if r.status_code != 200:
            return
        
        task = r.json()
        approvals = task.get("approvals", {}) or {}
        approvals[agent_name] = {"approved": approved, "at": datetime.utcnow().isoformat()}
        
        r = requests.patch(
            f"{PB_URL}/api/collections/tasks/records/{task_id}",
            headers=headers,
            json={"approvals": approvals}
        )
    except Exception as e:
        print(f"❌ Error updating approval: {e}")


def generate_sandor_review(task: dict, content: str) -> dict:
    """Sandor's brutal review"""
    # Simple keyword-based logic
    issues = []
    
    if len(content) < 500:
        issues.append("Too short. Weak.")
    if "innovative" in content.lower() or "disruptive" in content.lower():
        issues.append("Buzzword bullshit. Prove it or delete it.")
    if "best" in content.lower() and "why" not in content.lower():
        issues.append("Claims 'best' without proof. Empty.")
    
    if issues:
        return {
            "approved": False,
            "comment": f"This is shit.\n\n" + "\n".join(f"• {i}" for i in issues) + "\n\nFix it or burn it. — Sandor"
        }
    else:
        return {
            "approved": True,
            "comment": "It's not shit. Approved. — Sandor"
        }


def generate_daenerys_review(task: dict, content: str) -> dict:
    """Daenerys's strategic review"""
    # Check for strategic alignment
    if "vision" in task.get("title", "").lower():
        return {
            "approved": True,
            "comment": "This aligns with our vision. The strategy is sound. Approved for execution. — Daenerys"
        }
    
    if "differentiation" in content.lower():
        return {
            "approved": True,
            "comment": "Clear differentiation. This advances our position. Approved. — Daenerys"
        }
    
    return {
        "approved": True,
        "comment": "Strategically sound. Dracarys the competition. — Daenerys"
    }


def generate_brienne_review(task: dict, content: str) -> dict:
    """Brienne's SEO/quality review"""
    issues = []
    
    if content.count("#") < 2:
        issues.append("Poor header structure. Fix hierarchy.")
    if len(content.split()) < 200 and "blog" in task.get("title", "").lower():
        issues.append("Thin content. Depth required for ranking.")
    
    if issues:
        return {
            "approved": False,
            "comment": "My duty requires me to reject this.\n\n" + "\n".join(f"• {i}" for i in issues) + "\n\nStandards must be upheld. — Brienne"
        }
    
    return {
        "approved": True,
        "comment": "SEO standards met. Content quality acceptable. Approved. — Brienne"
    }


def generate_generic_review(agent_name: str, task: dict, content: str) -> dict:
    """Generic review for agents without specific logic"""
    return {
        "approved": True,
        "comment": f"Reviewed. No major issues found. Approved. — {agent_name.split('-')[0].capitalize()}"
    }

def run_agent_heartbeat(agent_name: str):
    """Execute one agent heartbeat"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{timestamp}] 💓 {agent_name} heartbeat")
    
    # Update status to working
    update_agent_status(agent_name, "working")
    
    # 1. Check for peer review tasks (highest priority)
    review_tasks = fetch_review_tasks(agent_name)
    if review_tasks:
        print(f"  📝 {len(review_tasks)} tasks to review")
        for task in review_tasks[:2]:  # Max 2 reviews per heartbeat
            conduct_peer_review(agent_name, task)
        log_activity(agent_name, "review_completed", review_tasks[0]["id"])
    
    # 2. Check for own tasks
    my_tasks = fetch_agent_tasks(agent_name)
    if my_tasks:
        task = my_tasks[0]
        print(f"  📋 Working on: {task['title'][:50]}")
        
        # Get appropriate worker and execute
        from core.agent_workers import get_worker
        worker = get_worker(agent_name)
        
        if worker:
            success = worker.work_on_task(task)
            if success:
                log_activity(agent_name, "work_completed", task["id"])
                print(f"  ✅ Work completed, moved to peer_review")
            else:
                log_activity(agent_name, "work_failed", task["id"])
                print(f"  ❌ Work failed")
        else:
            # No worker defined yet - just log
            log_activity(agent_name, "work_started", task["id"])
            print(f"  ⏳ Worker not implemented yet")
    else:
        print(f"  ✅ No tasks assigned")
    
    # Update status to idle
    update_agent_status(agent_name, "idle")
    print(f"  🏁 {agent_name} idle")

def create_schedules():
    """Create staggered schedules for all agents"""
    for agent_name, config in AGENTS.items():
        interval = config["interval"]
        offset = config["offset"]
        
        # Create the recurring job
        job = schedule.every(interval).minutes.do(
            run_agent_heartbeat, agent_name
        ).tag(agent_name)
        
        # Apply offset: delay first run by offset minutes
        # This creates staggered start times (0, 1, 2, 3... minutes offset)
        from datetime import datetime, timedelta
        job.next_run = datetime.now() + timedelta(minutes=offset)

def run_scheduler():
    """Main scheduler loop"""
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  🏰 Marketing HQ - Agent Scheduler                       ║")
    print("║  Heartbeat interval: Every 10 minutes (staggered)        ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Create schedules with staggered offsets
    create_schedules()
    
    print(f"🚀 Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📊 Agents: {', '.join(AGENTS.keys())}")
    print(f"⏱️  Stagger: 0-11 minute offsets applied")
    print("⏳ Running... (Ctrl+C to stop)\n")
    
    # Show first run times
    print("📅 First heartbeat schedule:")
    for job in schedule.jobs:
        agent = job.tags[0] if job.tags else "unknown"
        next_run = job.next_run.strftime('%H:%M:%S') if job.next_run else "ASAP"
        print(f"   {agent}: {next_run}")
    print()
    
    # Keep running - agents will wake up based on their staggered schedule
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    try:
        run_scheduler()
    except KeyboardInterrupt:
        print("\n\n👋 Scheduler stopped.")
