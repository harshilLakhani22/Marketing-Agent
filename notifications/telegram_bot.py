"""
Marketing HQ - Telegram Notification System
Sends alerts to human when tasks need attention
"""

import os
import json
import urllib.request
from datetime import datetime
from typing import Optional

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram_message(message: str, parse_mode: str = "HTML") -> bool:
    """Send message to Telegram"""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("⚠️ Telegram not configured. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID")
        return False
    
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        data = json.dumps({
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": parse_mode,
            "disable_web_page_preview": True,
        }).encode("utf-8")
        
        req = urllib.request.Request(url, data=data, headers={
            "Content-Type": "application/json"
        }, method="POST")
        
        with urllib.request.urlopen(req, timeout=10) as response:
            result = json.loads(response.read())
            return result.get("ok", False)
    except Exception as e:
        print(f"❌ Telegram send failed: {e}")
        return False

def notify_task_ready(task: dict, documents: list):
    """Notify human that task is ready for final review"""
    task_title = task.get("title", "Untitled")
    task_id = task.get("id", "")
    
    message = f"""🏰 <b>Marketing HQ</b>

✅ <b>Task Ready for Review</b>

<b>{task_title}</b>

Status: Approved by peers
Documents: {len(documents)}

Use /approve {task_id} to approve
Use /reject {task_id} [reason] to reject"""
    
    return send_telegram_message(message)

def notify_task_blocked(task: dict, reason: str):
    """Notify human that task is blocked"""
    task_title = task.get("title", "Untitled")
    assigned_to = task.get("assigned_to", "Unknown")
    
    message = f"""🏰 <b>Marketing HQ Alert</b>

🚫 <b>Task Blocked</b>

<b>{task_title}</b>
Assigned to: {assigned_to}
Reason: {reason}

Needs your attention."""
    
    return send_telegram_message(message)

def notify_mention(task: dict, author: str, comment: str):
    """Notify human they were mentioned in a comment"""
    task_title = task.get("title", "Untitled")
    
    # Extract first 100 chars of comment
    comment_preview = comment[:100] + "..." if len(comment) > 100 else comment
    
    message = f"""🏰 <b>Marketing HQ</b>

💬 <b>You were mentioned</b>

Task: <b>{task_title}</b>
By: {author}

"{comment_preview}"""
    
    return send_telegram_message(message)

def notify_daily_summary(stats: dict):
    """Send daily summary of agent activity"""
    message = f"""🏰 <b>Marketing HQ - Daily Summary</b>

📊 <b>Today's Activity</b>
Tasks Completed: {stats.get('completed', 0)}
In Progress: {stats.get('in_progress', 0)}
Pending Review: {stats.get('pending_review', 0)}
Blocked: {stats.get('blocked', 0)}

👥 <b>Agent Status</b>
{format_agent_status(stats.get('agents', {}))}

Use /status for full dashboard"""
    
    return send_telegram_message(message)

def format_agent_status(agents: dict) -> str:
    """Format agent status for Telegram"""
    lines = []
    for name, status in agents.items():
        emoji = "🟢" if status == "idle" else "🔴" if status == "working" else "🟡"
        lines.append(f"{emoji} {name}: {status}")
    return "\n".join(lines)[:500]  # Limit length

# Bot command handlers
COMMAND_HANDLERS = {}

def register_command(command: str, handler):
    """Register a Telegram bot command handler"""
    COMMAND_HANDLERS[command] = handler

def handle_telegram_command(command_text: str) -> str:
    """Handle incoming Telegram command"""
    parts = command_text.split()
    if not parts:
        return "Unknown command"
    
    command = parts[0].lower()
    args = parts[1:]
    
    if command in COMMAND_HANDLERS:
        return COMMAND_HANDLERS[command](args)
    
    # Default commands
    if command == "/start":
        return "🏰 Welcome to Marketing HQ!\n\nCommands:\n/status - Dashboard\n/tasks - View tasks\n/approve [id] - Approve task\n/reject [id] [reason] - Reject task"
    
    if command == "/help":
        return """🏰 Marketing HQ Commands:

/status - View system status
/tasks - List active tasks
/approve [task_id] - Approve task for publishing
/reject [task_id] [reason] - Reject with feedback
/blockers - Show blocked tasks
/agents - Show agent status
/summary - Daily activity summary"""
    
    return f"Unknown command: {command}. Use /help for available commands."
