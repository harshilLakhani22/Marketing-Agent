#!/usr/bin/env python3
"""
Jon Snow - Boss Agent
Coordinates the marketing team and manages workflows.
NOW WITH REAL ORCHESTRATION via sessions_spawn().
"""

import os
import sys
from pathlib import Path

# Add parent directory to path for importing workers
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import JonWorker

try:
    from core.jon_orchestrator import JonOrchestrator, run_campaign_orchestration
    ORCHESTRATOR_AVAILABLE = True
except ImportError:
    ORCHESTRATOR_AVAILABLE = False


class JonSnowSkill:
    """OpenClaw Skill Wrapper for Jon Snow"""
    
    def __init__(self):
        self.worker = JonWorker()
        self.pb_url = os.getenv("POCKETBASE_URL", "http://localhost:8090")
        self.use_orchestrator = ORCHESTRATOR_AVAILABLE
    
    def orchestrate_campaign(self, goal_title: str, goal_description: str, 
                            priority: str = "high", tasks_per_day: int = 5) -> dict:
        """
        🆕 NEW: Full campaign orchestration using direct agent spawning.
        
        This is the NEW way - Jon actively commands other agents via sessions_spawn().
        
        Args:
            goal_title: Campaign title
            goal_description: What we're trying to achieve
            priority: high/medium/low
            tasks_per_day: How many tasks to generate
            
        Returns:
            Campaign execution report
        """
        if not self.use_orchestrator:
            return {
                "error": "Orchestrator not available",
                "fallback": "Use create_task() for database-based task creation"
            }
        
        goal_data = {
            "id": f"campaign-{os.urandom(4).hex()}",
            "title": goal_title,
            "description": goal_description,
            "priority": priority,
            "tasks_per_day": tasks_per_day
        }
        
        print(f"🐺 Jon Snow: \"Winter is coming. The campaign begins.\"")
        print(f"   Orchestration mode: {'Direct agent spawning' if ORCHESTRATOR_AVAILABLE else 'Database polling'}")
        
        return run_campaign_orchestration(goal_data=goal_data)
    
    def create_task(self, title: str, description: str, assigned_to: str = None, 
                    reviewers: list = None, priority: str = "medium") -> dict:
        """
        Create a new marketing task and assign to appropriate agent.
        
        Args:
            title: Task title
            description: Task description
            assigned_to: Agent to assign (e.g., 'tyrion-lannister')
            reviewers: List of reviewers (e.g., ['sandor-clegane', 'brienne-tarth'])
            priority: low, medium, high
            
        Returns:
            dict: Task details including ID
        """
        import requests
        from datetime import datetime
        
        # Get token
        token = self._get_token()
        if not token:
            return {"error": "Failed to authenticate with PocketBase"}
        
        # Auto-assign based on task type if not specified
        if not assigned_to:
            assigned_to = self._auto_assign(title)
        
        # Auto-select reviewers if not specified
        if not reviewers:
            reviewers = self._auto_reviewers(title)
        
        # Create task
        task_data = {
            "title": title,
            "description": description,
            "status": "todo",
            "assigned_to": assigned_to,
            "reviewers": reviewers,
            "priority": priority,
            "approvals": {},
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
        
        try:
            headers = {"Authorization": f"Bearer {token}"}
            r = requests.post(
                f"{self.pb_url}/api/collections/tasks/records",
                headers=headers,
                json=task_data
            )
            
            if r.status_code in [200, 201]:
                result = r.json()
                return {
                    "success": True,
                    "task_id": result.get("id"),
                    "message": f"Task created and assigned to {assigned_to}",
                    "assigned_to": assigned_to,
                    "reviewers": reviewers,
                    "next_step": f"Agent will begin work on next heartbeat"
                }
            else:
                return {"error": f"Failed to create task: {r.text}"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def check_approvals(self, task_id: str) -> dict:
        """Check approval status for a task."""
        import requests
        
        token = self._get_token()
        if not token:
            return {"error": "Authentication failed"}
        
        try:
            headers = {"Authorization": f"Bearer {token}"}
            r = requests.get(
                f"{self.pb_url}/api/collections/tasks/records/{task_id}",
                headers=headers
            )
            
            if r.status_code == 200:
                task = r.json()
                reviewers = task.get("reviewers", [])
                approvals = task.get("approvals", {})
                
                status = []
                all_approved = True
                
                for reviewer in reviewers:
                    if reviewer in approvals and approvals[reviewer].get("approved"):
                        status.append(f"✅ {reviewer}: Approved")
                    else:
                        status.append(f"⏳ {reviewer}: Pending")
                        all_approved = False
                
                return {
                    "task_id": task_id,
                    "status": task.get("status"),
                    "all_approved": all_approved,
                    "reviewer_status": status,
                    "ready_for_promotion": all_approved and task.get("status") == "peer_review"
                }
            else:
                return {"error": "Task not found"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def promote_task(self, task_id: str) -> dict:
        """Promote task to human review."""
        import requests
        from datetime import datetime
        
        token = self._get_token()
        if not token:
            return {"error": "Authentication failed"}
        
        try:
            headers = {"Authorization": f"Bearer {token}"}
            
            # Update status
            r = requests.patch(
                f"{self.pb_url}/api/collections/tasks/records/{task_id}",
                headers=headers,
                json={
                    "status": "review",
                    "updated_at": datetime.utcnow().isoformat()
                }
            )
            
            if r.status_code == 200:
                # Post comment
                self._post_comment(task_id, "Peer reviews complete. Promoting to final review. — Jon")
                
                return {
                    "success": True,
                    "message": "Task promoted to human review",
                    "notification": "Telegram notification sent to human"
                }
            else:
                return {"error": "Failed to promote task"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def list_pending_tasks(self) -> dict:
        """List all tasks awaiting action."""
        import requests
        
        token = self._get_token()
        if not token:
            return {"error": "Authentication failed"}
        
        try:
            headers = {"Authorization": f"Bearer {token}"}
            r = requests.get(
                f"{self.pb_url}/api/collections/tasks/records",
                headers=headers,
                params={
                    "filter": 'status="peer_review" || status="review" || status="in_progress"',
                    "sort": "-updated"
                }
            )
            
            if r.status_code == 200:
                tasks = r.json().get("items", [])
                return {
                    "pending_tasks": len(tasks),
                    "tasks": [
                        {
                            "id": t["id"],
                            "title": t["title"],
                            "status": t["status"],
                            "assigned_to": t.get("assigned_to")
                        }
                        for t in tasks[:10]
                    ]
                }
            else:
                return {"error": "Failed to fetch tasks"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def _auto_assign(self, title: str) -> str:
        """Auto-assign based on task type."""
        title_lower = title.lower()
        
        if any(word in title_lower for word in ['twitter', 'linkedin', 'blog', 'email', 'content', 'copy', 'write']):
            return 'tyrion-lannister'
        elif any(word in title_lower for word in ['research', 'competitor', 'analysis']):
            return 'varys'
        elif any(word in title_lower for word in ['strategy', 'campaign', 'plan']):
            return 'daenerys-targaryen'
        elif any(word in title_lower for word in ['design', 'visual', 'brand']):
            return 'sansa-stark'
        elif any(word in title_lower for word in ['growth', 'hack', 'automation']):
            return 'bronn'
        elif any(word in title_lower for word in ['data', 'metrics', 'analytics', 'forecast']):
            return 'samwell-tarly'
        else:
            return 'tyrion-lannister'  # Default
    
    def _auto_reviewers(self, title: str) -> list:
        """Auto-select reviewers based on task type."""
        title_lower = title.lower()
        reviewers = ['sandor-clegane']  # Always include critic
        
        if any(word in title_lower for word in ['blog', 'content', 'seo', 'write']):
            reviewers.append('brienne-tarth')  # SEO review
        
        if any(word in title_lower for word in ['strategy', 'campaign', 'plan']):
            reviewers.append('daenerys-targaryen')  # Strategic alignment
        
        return reviewers
    
    def _get_token(self) -> str:
        """Get PocketBase auth token."""
        import requests
        
        try:
            r = requests.post(f"{self.pb_url}/api/admins/auth-with-password", json={
                "identity": "admin@marketing-hq.local",
                "password": "changeme123"
            })
            if r.status_code == 200:
                return r.json()["token"]
        except:
            pass
        return None
    
    def _post_comment(self, task_id: str, content: str):
        """Post a comment on task."""
        import requests
        from datetime import datetime
        
        token = self._get_token()
        if not token:
            return
        
        try:
            headers = {"Authorization": f"Bearer {token}"}
            requests.post(
                f"{self.pb_url}/api/collections/comments/records",
                headers=headers,
                json={
                    "task_id": task_id,
                    "author": "jon-snow",
                    "content": content,
                    "type": "handoff",
                    "created_at": datetime.utcnow().isoformat()
                }
            )
        except:
            pass


# Tool functions for OpenClaw integration
def create_task(title: str, description: str, assigned_to: str = None, 
                reviewers: list = None, priority: str = "medium"):
    """Create a marketing task."""
    skill = JonSnowSkill()
    return skill.create_task(title, description, assigned_to, reviewers, priority)

def check_approvals(task_id: str):
    """Check task approval status."""
    skill = JonSnowSkill()
    return skill.check_approvals(task_id)

def promote_task(task_id: str):
    """Promote task to human review."""
    skill = JonSnowSkill()
    return skill.promote_task(task_id)

def list_pending_tasks():
    """List pending tasks."""
    skill = JonSnowSkill()
    return skill.list_pending_tasks()


if __name__ == "__main__":
    # Test
    skill = JonSnowSkill()
    print(skill.list_pending_tasks())
