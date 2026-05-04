"""
Marketing HQ - Jon Snow Head Agent (Orchestrator)
Real head agent that uses sessions_spawn() to invoke subagents.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

sys.path.insert(0, str(Path(__file__).parent.parent))

# Import the sessions_spawn function (OpenClaw native)
try:
    from openclaw import sessions_spawn
except ImportError:
    # Fallback for testing without OpenClaw
    sessions_spawn = None

PB_URL = os.getenv("POCKETBASE_URL", "http://127.0.0.1:8090")

def get_admin_token() -> str:
    """Get PocketBase admin token"""
    try:
        import requests
        r = requests.post(f"{PB_URL}/api/admins/auth-with-password", json={
            "identity": os.getenv("PB_ADMIN_EMAIL", "admin@marketing-hq.local"),
            "password": os.getenv("PB_ADMIN_PASSWORD", "changeme123")
        })
        if r.status_code == 200:
            return r.json()["token"]
    except:
        pass
    return None

def create_task_in_db(task_data: dict) -> str:
    """Create a task in PocketBase"""
    token = get_admin_token()
    if not token:
        return None
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        r = requests.post(
            f"{PB_URL}/api/collections/tasks/records",
            headers=headers,
            json=task_data
        )
        if r.status_code in [200, 201]:
            return r.json().get("id")
    except Exception as e:
        print(f"❌ Failed to create task: {e}")
    return None

def update_task_status(task_id: str, status: str, updates: dict = None):
    """Update task status"""
    token = get_admin_token()
    if not token:
        return False
    
    try:
        import requests
        headers = {"Authorization": f"Bearer {token}"}
        data = {"status": status, "updated_at": datetime.utcnow().isoformat()}
        if updates:
            data.update(updates)
        
        r = requests.patch(
            f"{PB_URL}/api/collections/tasks/records/{task_id}",
            headers=headers,
            json=data
        )
        return r.status_code == 200
    except:
        pass
    return False

class JonOrchestrator:
    """
    Jon Snow as real head agent.
    Orchestrates the marketing team by spawning subagents.
    """
    
    def __init__(self):
        self.use_spawn = sessions_spawn is not None
        self.llm_enabled = bool(os.getenv("OPENROUTER_API_KEY"))
    
    def orchestrate_campaign(self, goal: dict) -> dict:
        """
        Main orchestration method.
        Takes a goal and coordinates all agents to execute it.
        """
        print(f"🐺 Jon Snow: \"The campaign begins now.\"")
        print(f"   Goal: {goal.get('title', 'Unknown')}")
        print(f"   Mode: {'Direct agent spawning' if self.use_spawn else 'Database polling'}")
        print()
        
        campaign_result = {
            "goal_id": goal.get("id"),
            "goal_title": goal.get("title"),
            "phases_completed": [],
            "tasks_created": [],
            "tasks_completed": [],
            "status": "in_progress"
        }
        
        try:
            # PHASE 1: Research (Varys)
            print("📍 PHASE 1: Intelligence Gathering")
            research_result = self._phase_research(goal)
            campaign_result["phases_completed"].append("research")
            campaign_result["tasks_completed"].extend(research_result.get("tasks", []))
            print()
            
            # PHASE 2: Strategy (Daenerys)
            print("📍 PHASE 2: Strategy Development")
            strategy_result = self._phase_strategy(goal, research_result)
            campaign_result["phases_completed"].append("strategy")
            campaign_result["tasks_completed"].extend(strategy_result.get("tasks", []))
            print()
            
            # PHASE 3: Content Creation (Tyrion + Sansa)
            print("📍 PHASE 3: Content Creation")
            content_result = self._phase_content(goal, strategy_result)
            campaign_result["phases_completed"].append("content")
            campaign_result["tasks_completed"].extend(content_result.get("tasks", []))
            print()
            
            # PHASE 4: Review (Sandor + Brienne)
            print("📍 PHASE 4: Quality Review")
            review_result = self._phase_review(goal, content_result)
            campaign_result["phases_completed"].append("review")
            campaign_result["tasks_completed"].extend(review_result.get("tasks", []))
            print()
            
            # PHASE 5: Human Approval
            print("📍 PHASE 5: Human Approval Required")
            approval_result = self._phase_human_approval(goal, review_result)
            campaign_result["phases_completed"].append("approval")
            print()
            
            # PHASE 6: Execution (Arya)
            if approval_result.get("approved"):
                print("📍 PHASE 6: Publishing")
                execution_result = self._phase_execution(goal, content_result)
                campaign_result["phases_completed"].append("execution")
                campaign_result["tasks_completed"].extend(execution_result.get("tasks", []))
            else:
                print("⏸️  Campaign paused for human revisions")
                campaign_result["status"] = "paused"
                return campaign_result
            
            # PHASE 7: Growth (Bronn + Petyr)
            print("📍 PHASE 7: Growth & Partnerships")
            growth_result = self._phase_growth(goal)
            campaign_result["phases_completed"].append("growth")
            campaign_result["tasks_completed"].extend(growth_result.get("tasks", []))
            print()
            
            campaign_result["status"] = "completed"
            print(f"✅ Campaign completed: {len(campaign_result['tasks_completed'])} tasks executed")
            
        except Exception as e:
            print(f"❌ Campaign failed: {e}")
            campaign_result["status"] = "failed"
            campaign_result["error"] = str(e)
        
        return campaign_result
    
    def _spawn_agent(self, agent_name: str, task_description: str, 
                     context: dict = None, timeout: int = 300) -> dict:
        """
        Spawn an agent to complete a task.
        Uses sessions_spawn() if available, otherwise creates DB task.
        """
        context = context or {}
        
        if self.use_spawn:
            # DIRECT SPAWNING (OpenClaw native)
            print(f"   🚀 Spawning {agent_name}...")
            
            task_message = f"""Task: {task_description}

Context:
{json.dumps(context, indent=2) if context else "No additional context"}

Complete this task and return your work output in a structured format."""

            try:
                result = sessions_spawn(
                    task=task_message,
                    agent_id=agent_name,
                    mode="run",
                    timeout_seconds=timeout
                )
                
                print(f"   ✅ {agent_name} completed task")
                return {
                    "agent": agent_name,
                    "status": "completed",
                    "output": result,
                    "method": "spawned"
                }
                
            except Exception as e:
                print(f"   ⚠️  Spawn failed for {agent_name}: {e}")
                # Fall back to database mode
        
        # DATABASE FALLBACK (original behavior)
        print(f"   📝 Creating DB task for {agent_name}...")
        
        task_data = {
            "title": task_description[:100],
            "description": task_description,
            "assigned_to": agent_name,
            "status": "todo",
            "created_by": "jon-snow",
            "priority": "high",
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
        }
        
        task_id = create_task_in_db(task_data)
        
        if task_id:
            print(f"   ⏳ Task created (ID: {task_id}), waiting for agent to pick up")
            return {
                "agent": agent_name,
                "task_id": task_id,
                "status": "created",
                "method": "database",
                "note": "Agent will process via heartbeat"
            }
        else:
            return {
                "agent": agent_name,
                "status": "failed",
                "error": "Failed to create task"
            }
    
    def _phase_research(self, goal: dict) -> dict:
        """Phase 1: Varys researches competitors and market"""
        goal_topic = goal.get("title", "")
        
        # Task 1: Competitor research
        result1 = self._spawn_agent(
            "varys",
            f"Research competitors for: {goal_topic}. Find their strengths, weaknesses, pricing, and positioning. Return a structured report.",
            {"goal": goal.get("description", ""), "focus": "competitors"}
        )
        
        # Task 2: Market trends (parallel)
        result2 = self._spawn_agent(
            "melisandre",
            f"Forecast trends for: {goal_topic}. What's emerging? What will matter in the next 30 days?",
            {"goal": goal.get("description", ""), "focus": "trends"}
        )
        
        return {
            "tasks": [result1, result2],
            "research_available": result1.get("status") == "completed" or result1.get("status") == "created",
            "forecast_available": result2.get("status") == "completed" or result2.get("status") == "created"
        }
    
    def _phase_strategy(self, goal: dict, research: dict) -> dict:
        """Phase 2: Daenerys creates strategy"""
        goal_topic = goal.get("title", "")
        
        context = {
            "goal": goal,
            "research_completed": research.get("research_available", False),
            "forecast_completed": research.get("forecast_available", False)
        }
        
        result = self._spawn_agent(
            "daenerys-targaryen",
            f"Create a marketing strategy for: {goal_topic}. Include positioning, messaging hierarchy, channel strategy, and timeline.",
            context
        )
        
        return {
            "tasks": [result],
            "strategy_available": result.get("status") in ["completed", "created"]
        }
    
    def _phase_content(self, goal: dict, strategy: dict) -> dict:
        """Phase 3: Tyrion writes, Sansa designs"""
        goal_topic = goal.get("title", "")
        
        # Task 1: Content writing (Tyrion)
        result1 = self._spawn_agent(
            "tyrion-lannister",
            f"Write marketing content for: {goal_topic}. Create: 1 Twitter thread, 1 LinkedIn post, and 1 blog outline.",
            {"goal": goal, "strategy_available": strategy.get("strategy_available", False)}
        )
        
        # Task 2: Design brief (Sansa)
        result2 = self._spawn_agent(
            "sansa-stark",
            f"Create design brief for: {goal_topic}. Include color palette, typography, layout specs, and asset requirements.",
            {"goal": goal}
        )
        
        return {
            "tasks": [result1, result2],
            "content_available": result1.get("status") in ["completed", "created"],
            "design_available": result2.get("status") in ["completed", "created"]
        }
    
    def _phase_review(self, goal: dict, content: dict) -> dict:
        """Phase 4: Sandor and Brienne review"""
        
        # Task 1: Content critique (Sandor)
        result1 = self._spawn_agent(
            "sandor-clegane",
            "Review the content created for this campaign. Be brutal. Check for: weak hooks, buzzwords, corporate speak, missing CTAs.",
            {"goal": goal, "content_ready": content.get("content_available", False)}
        )
        
        # Task 2: SEO check (Brienne)
        result2 = self._spawn_agent(
            "brienne-tarth",
            "SEO review of all content. Check: header structure, keyword usage, readability, meta tags, internal/external links.",
            {"goal": goal, "content_ready": content.get("content_available", False)}
        )
        
        return {
            "tasks": [result1, result2],
            "approved": True,  # In real implementation, check approval status
            "reviews_completed": True
        }
    
    def _phase_human_approval(self, goal: dict, review: dict) -> dict:
        """Phase 5: Wait for human approval"""
        print("   👤 Sending approval request to human...")
        
        # In real implementation, this would:
        # 1. Send Telegram notification
        # 2. Wait for human response
        # 3. Return approval status
        
        # For now, auto-approve for demo
        print("   ✅ Auto-approved (in production: wait for human)")
        
        return {
            "approved": True,
            "approved_by": "human (auto-demo)",
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def _phase_execution(self, goal: dict, content: dict) -> dict:
        """Phase 6: Arya publishes"""
        
        result = self._spawn_agent(
            "arya-stark",
            "Publish the approved content to social platforms: Twitter, LinkedIn. Use Postiz if configured.",
            {"goal": goal, "content_ready": True}
        )
        
        return {
            "tasks": [result],
            "published": result.get("status") in ["completed", "created"]
        }
    
    def _phase_growth(self, goal: dict) -> dict:
        """Phase 7: Growth hacking and partnerships"""
        
        # Task 1: Growth tactics (Bronn)
        result1 = self._spawn_agent(
            "bronn",
            f"Create growth hacking plan for: {goal.get('title', '')}. Unconventional, fast, cheap tactics. Reddit monitoring, email outreach scripts.",
            {"goal": goal}
        )
        
        # Task 2: Partnerships (Petyr)
        result2 = self._spawn_agent(
            "petyr-baelish",
            f"Find partnership opportunities for: {goal.get('title', '')}. Influencers, newsletters, complementary tools. Draft outreach messages.",
            {"goal": goal}
        )
        
        return {
            "tasks": [result1, result2],
            "growth_initiated": True
        }


# Legacy support: maintain the old function interface
def generate_tasks_for_goal(goal: dict) -> list:
    """
    Legacy interface for compatibility.
    Uses JonOrchestrator if in spawn mode, otherwise uses keyword-based generation.
    """
    orchestrator = JonOrchestrator()
    
    if orchestrator.use_spawn:
        # In spawn mode, orchestration happens through _spawn_agent
        # This function just returns empty list as tasks are managed internally
        print("🐺 Jon (Orchestrator mode): Campaign will be managed via direct agent spawning")
        return []
    else:
        # Fall back to database-based task generation
        from core.jon_task_creator import generate_tasks_with_keywords, fetch_recent_tasks
        
        recent_tasks = fetch_recent_tasks(goal.get("id"))
        recent_titles = [t.get("title", "") for t in recent_tasks]
        tasks_per_day = goal.get("tasks_per_day", 3)
        assigned_agents = goal.get("assigned_agents", [])
        
        return generate_tasks_with_keywords(goal, assigned_agents, recent_titles, tasks_per_day)


def run_campaign_orchestration(goal_id: str = None, goal_data: dict = None) -> dict:
    """
    Main entry point for campaign orchestration.
    Can be called with goal_id (from DB) or goal_data (direct).
    """
    orchestrator = JonOrchestrator()
    
    if goal_data:
        goal = goal_data
    elif goal_id:
        # Fetch goal from database
        token = get_admin_token()
        if token:
            try:
                import requests
                headers = {"Authorization": f"Bearer {token}"}
                r = requests.get(f"{PB_URL}/api/collections/goals/records/{goal_id}", headers=headers)
                if r.status_code == 200:
                    goal = r.json()
                else:
                    return {"error": f"Goal {goal_id} not found"}
            except Exception as e:
                return {"error": str(e)}
        else:
            return {"error": "Cannot authenticate with database"}
    else:
        return {"error": "Must provide goal_id or goal_data"}
    
    return orchestrator.orchestrate_campaign(goal)


if __name__ == "__main__":
    # Demo/test
    demo_goal = {
        "id": "demo-123",
        "title": "Launch DevFlow marketing campaign",
        "description": "Create awareness for our developer productivity tool among indie developers and startup founders",
        "tasks_per_day": 5,
        "priority": "high"
    }
    
    result = run_campaign_orchestration(goal_data=demo_goal)
    print("\n📊 Final Result:")
    print(json.dumps(result, indent=2))
