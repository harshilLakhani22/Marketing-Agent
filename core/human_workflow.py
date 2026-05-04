"""
Marketing HQ - Human Approval Workflow
Handles human review and approval of completed tasks
"""

import os
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from notifications.telegram_bot import (
    notify_task_ready, notify_task_blocked, notify_mention,
    register_command, send_telegram_message
)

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

def fetch_task(task_id: str) -> dict:
    """Fetch task by ID"""
    token = get_admin_token()
    if not token:
        return None
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(f"{PB_URL}/api/collections/tasks/records/{task_id}", headers=headers)
        if r.status_code == 200:
            return r.json()
    except:
        pass
    return None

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
            params={"filter": f'task_id="{task_id}"', "sort": "-created"}
        )
        if r.status_code == 200:
            return r.json().get("items", [])
    except:
        pass
    return []

def update_task_status(task_id: str, status: str, details: dict = None) -> bool:
    """Update task status"""
    token = get_admin_token()
    if not token:
        return False
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        data = {
            "status": status,
            "updated_at": datetime.utcnow().isoformat()
        }
        if details:
            data.update(details)
        
        r = requests.patch(
            f"{PB_URL}/api/collections/tasks/records/{task_id}",
            headers=headers,
            json=data
        )
        return r.status_code == 200
    except:
        pass
    return False

def post_comment(task_id: str, author: str, content: str, comment_type: str = "general"):
    """Post a comment on a task"""
    token = get_admin_token()
    if not token:
        return False
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.post(
            f"{PB_URL}/api/collections/comments/records",
            headers=headers,
            json={
                "task_id": task_id,
                "author": author,
                "content": content,
                "type": comment_type,
                "created_at": datetime.utcnow().isoformat()
            }
        )
        return r.status_code in [200, 201]
    except:
        pass
    return False

# Telegram Command Handlers
def cmd_status(args: list) -> str:
    """Get system status"""
    token = get_admin_token()
    if not token:
        return "❌ System not available"
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Count tasks by status
        statuses = ["backlog", "todo", "in_progress", "peer_review", "review", "done"]
        counts = {}
        
        for status in statuses:
            r = requests.get(
                f"{PB_URL}/api/collections/tasks/records",
                headers=headers,
                params={"filter": f'status="{status}"', "limit": 1}
            )
            if r.status_code == 200:
                total = r.json().get("totalItems", 0)
                counts[status] = total
        
        return f"""🏰 Marketing HQ Status

📊 Tasks:
• Backlog: {counts.get('backlog', 0)}
• Todo: {counts.get('todo', 0)}
• In Progress: {counts.get('in_progress', 0)}
• Peer Review: {counts.get('peer_review', 0)}
• Ready for You: {counts.get('review', 0)}
• Done: {counts.get('done', 0)}

Use /tasks to see details"""
    except Exception as e:
        return f"❌ Error: {e}"

def cmd_tasks(args: list) -> str:
    """List tasks waiting for human"""
    token = get_admin_token()
    if not token:
        return "❌ System not available"
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get tasks in review (waiting for human)
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": 'status="review"',
                "sort": "-updated",
                "limit": 5
            }
        )
        
        if r.status_code != 200:
            return "❌ Failed to fetch tasks"
        
        tasks = r.json().get("items", [])
        
        if not tasks:
            return "✅ No tasks waiting for your review!"
        
        lines = ["🏰 Tasks Ready for Your Review:\n"]
        for t in tasks:
            lines.append(f"\n📝 {t['title'][:50]}")
            lines.append(f"ID: {t['id']}")
            lines.append(f"By: {t.get('assigned_to', 'Unknown')}")
            lines.append(f"Approve: /approve {t['id']}")
        
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Error: {e}"

def cmd_approve(args: list) -> str:
    """Approve a task"""
    if not args:
        return "❌ Usage: /approve [task_id]"
    
    task_id = args[0]
    task = fetch_task(task_id)
    
    if not task:
        return f"❌ Task {task_id} not found"
    
    if task.get("status") != "review":
        return f"⚠️ Task is '{task.get('status')}', not ready for approval"
    
    # Update to approved
    if update_task_status(task_id, "approved"):
        post_comment(task_id, "human", "Approved. Ready to ship. — [You]")
        
        # Notify Arya (executor)
        send_telegram_message(f"🏰 Task approved and ready to execute:\n\n{task.get('title', '')}")
        
        return f"✅ Task approved!\n\n'{task.get('title', '')}'\n\nArya will execute it soon."
    
    return "❌ Failed to approve task"

def cmd_reject(args: list) -> str:
    """Reject a task with feedback"""
    if len(args) < 2:
        return "❌ Usage: /reject [task_id] [reason]"
    
    task_id = args[0]
    reason = " ".join(args[1:])
    
    task = fetch_task(task_id)
    if not task:
        return f"❌ Task {task_id} not found"
    
    # Move back to todo with feedback
    if update_task_status(task_id, "todo", {"blocked_reason": reason}):
        post_comment(task_id, "human", f"Needs revision: {reason} — [You]", "feedback")
        
        return f"📝 Task returned for revision\n\n'{task.get('title', '')}'\n\nFeedback: {reason}"
    
    return "❌ Failed to reject task"

def cmd_blockers(args: list) -> str:
    """Show blocked tasks"""
    token = get_admin_token()
    if not token:
        return "❌ System not available"
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get blocked tasks (stuck for >24h or has blocker reason)
        since = (datetime.utcnow() - timedelta(hours=24)).isoformat()
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'status="in_progress" && updated_at<"{since}"',
                "sort": "-updated",
                "limit": 5
            }
        )
        
        if r.status_code != 200:
            return "❌ Failed to fetch"
        
        tasks = r.json().get("items", [])
        
        if not tasks:
            return "✅ No blocked tasks!"
        
        lines = ["🚫 Potentially Blocked Tasks:\n"]
        for t in tasks:
            lines.append(f"\n⚠️ {t['title'][:50]}")
            lines.append(f"Assigned: {t.get('assigned_to', 'Unknown')}")
            lines.append(f"Stuck for: >24 hours")
        
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Error: {e}"

def cmd_agents(args: list) -> str:
    """Show agent status"""
    token = get_admin_token()
    if not token:
        return "❌ System not available"
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.get(
            f"{PB_URL}/api/collections/agents/records",
            headers=headers
        )
        
        if r.status_code != 200:
            return "❌ Failed to fetch"
        
        agents = r.json().get("items", [])
        
        lines = ["👥 Agent Status:\n"]
        for a in agents:
            status = a.get("status", "unknown")
            emoji = "🟢" if status == "idle" else "🔴" if status == "working" else "🟡"
            lines.append(f"{emoji} {a.get('name', 'Unknown')}: {status}")
        
        return "\n".join(lines)
    except Exception as e:
        return f"❌ Error: {e}"

# Register commands
def register_all_commands():
    """Register all Telegram commands"""
    register_command("/status", cmd_status)
    register_command("/tasks", cmd_tasks)
    register_command("/approve", cmd_approve)
    register_command("/reject", cmd_reject)
    register_command("/blockers", cmd_blockers)
    register_command("/agents", cmd_agents)

def check_human_reviews():
    """
    Check for tasks ready for human review and notify.
    Run this periodically to alert human.
    """
    token = get_admin_token()
    if not token:
        return 0
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        
        # Get tasks moved to review in last hour that haven't been notified
        since = (datetime.utcnow() - timedelta(hours=1)).isoformat()
        r = requests.get(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            params={
                "filter": f'status="review" && updated_at>"{since}"',
            }
        )
        
        if r.status_code != 200:
            return 0
        
        tasks = r.json().get("items", [])
        notified = 0
        
        for task in tasks:
            docs = fetch_task_documents(task["id"])
            if notify_task_ready(task, docs):
                notified += 1
        
        return notified
    except:
        pass
    return 0

if __name__ == "__main__":
    # Register commands on import
    register_all_commands()
    
    # Test
    print(cmd_status([]))
