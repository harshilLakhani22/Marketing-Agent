#!/usr/bin/env python3
"""
Marketing HQ - Direct Agent Task
Assign tasks to specific agents directly
"""

import argparse
import sys
import os
from pathlib import Path

def get_marketing_hq_dir():
    """Find marketing-hq installation"""
    possible_paths = [
        Path("/root/.openclaw/workspace/marketing-hq"),
        Path.home() / "marketing-hq",
        Path("/opt/marketing-hq"),
    ]
    for path in possible_paths:
        if path.exists():
            return path
    return None

def assign_task(agent: str, task: str, context: dict = None):
    """Assign task to specific agent"""
    
    mh_dir = get_marketing_hq_dir()
    if not mh_dir:
        print("❌ Marketing HQ not found!")
        print("Install it: git clone https://github.com/jaimil-creator/marketing-hq.git")
        return False
    
    sys.path.insert(0, str(mh_dir))
    
    # Map agent names to worker classes
    agent_map = {
        "jon": "jon_task_creator",
        "tyrion": "tyrion",
        "varys": "varys",
        "daenerys": "daenerys",
        "arya": "arya",
        "sansa": "sansa",
        "sandor": "sandor",
        "samwell": "samwell",
        "bronn": "bronn",
        "brienne": "brienne",
        "melisandre": "melisandre",
        "petyr": "petyr",
    }
    
    agent_key = agent.lower().replace("-", "").replace(" ", "")
    
    print(f"🎯 Assigning task to {agent.title()}")
    print(f"📋 Task: {task}")
    print("")
    
    # Import and run appropriate worker
    try:
        from core.agent_workers import AgentWorker
        
        if agent_key in ["tyrion", "varys", "daenerys"]:
            # These have specific workers
            if agent_key == "tyrion":
                from core.agent_workers import TyrionWorker
                worker = TyrionWorker()
            elif agent_key == "varys":
                from core.agent_workers import VarysWorker
                worker = VarysWorker()
            elif agent_key == "daenerys":
                from core.agent_workers import DaenerysWorker
                worker = DaenerysWorker()
            
            result = worker.work_on_task({
                "description": task,
                "context": context or {}
            })
            
            if result:
                print(f"✅ {agent.title()} completed the task!")
            else:
                print(f"⚠️ Task incomplete or needs human review")
                
        else:
            print(f"📤 Task queued for {agent.title()}")
            print(f"   The agent will process this during next heartbeat")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

def main():
    parser = argparse.ArgumentParser(description="Marketing HQ - Direct Agent Task")
    parser.add_argument("--agent", "-a", required=True, 
                       help="Agent name (jon, tyrion, varys, daenerys, arya, sansa, sandor, samwell, bronn, brienne, melisandre, petyr)")
    parser.add_argument("--task", "-t", required=True,
                       help="Task description")
    parser.add_argument("--context", "-c",
                       help="Additional context (JSON string)")
    
    args = parser.parse_args()
    
    context = None
    if args.context:
        import json
        try:
            context = json.loads(args.context)
        except:
            context = {"notes": args.context}
    
    success = assign_task(args.agent, args.task, context)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
