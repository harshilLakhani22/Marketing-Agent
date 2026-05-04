"""
Marketing HQ - Database Schema Initialization
Sets up PocketBase collections for the multi-agent system
"""

import requests
import json
import time
import sys

BASE_URL = "http://127.0.0.1:8090"
ADMIN_EMAIL = "admin@marketing-hq.local"
ADMIN_PASSWORD = "changeme123"

def wait_for_pocketbase():
    """Wait for PocketBase to be ready"""
    print("  ⏳ Waiting for PocketBase...")
    for i in range(30):
        try:
            r = requests.get(f"{BASE_URL}/api/health", timeout=5)
            if r.status_code == 200:
                print("  ✅ PocketBase is ready")
                return True
        except:
            pass
        time.sleep(1)
    print("  ❌ PocketBase failed to start")
    return False

def create_admin():
    """Create admin account if it doesn't exist"""
    try:
        # Try to login first
        r = requests.post(f"{BASE_URL}/api/admins/auth-with-password", json={
            "identity": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        })
        if r.status_code == 200:
            print("  ✅ Admin account exists")
            return r.json()["token"]
    except:
        pass
    
    # Create admin (only works on first setup)
    try:
        r = requests.post(f"{BASE_URL}/api/admins", json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD,
            "passwordConfirm": ADMIN_PASSWORD
        })
        if r.status_code == 200:
            print("  ✅ Admin account created")
            # Login to get token
            r = requests.post(f"{BASE_URL}/api/admins/auth-with-password", json={
                "identity": ADMIN_EMAIL,
                "password": ADMIN_PASSWORD
            })
            return r.json()["token"]
    except Exception as e:
        print(f"  ⚠️ Admin setup: {e}")
    
    return None

def create_collection(token, name, schema, rules=None):
    """Create a PocketBase collection"""
    headers = {"Authorization": f"Bearer {token}"}
    
    # Check if collection exists
    r = requests.get(f"{BASE_URL}/api/collections/{name}", headers=headers)
    if r.status_code == 200:
        print(f"  ✅ Collection '{name}' already exists")
        return True
    
    # Create collection
    data = {
        "name": name,
        "type": "base",
        "schema": schema,
        "listRule": rules.get("list", "") if rules else "",
        "viewRule": rules.get("view", "") if rules else "",
        "createRule": rules.get("create", "") if rules else "",
        "updateRule": rules.get("update", "") if rules else "",
        "deleteRule": rules.get("delete", "") if rules else "",
    }
    
    r = requests.post(f"{BASE_URL}/api/collections", headers=headers, json=data)
    if r.status_code in [200, 201]:
        print(f"  ✅ Created collection: {name}")
        return True
    else:
        print(f"  ❌ Failed to create '{name}': {r.text}")
        return False

def main():
    print("\n📊 Marketing HQ Database Setup\n")
    
    if not wait_for_pocketbase():
        sys.exit(1)
    
    token = create_admin()
    if not token:
        print("❌ Could not authenticate with PocketBase")
        sys.exit(1)
    
    # Define collections
    collections = [
        # Agents collection
        ("agents", [
            {"name": "name", "type": "text", "required": True},
            {"name": "role", "type": "text", "required": True},
            {"name": "specialty", "type": "text", "required": True},
            {"name": "personality", "type": "text", "required": True},
            {"name": "status", "type": "select", "required": True, "options": {"values": ["idle", "working", "blocked"]}},
            {"name": "last_heartbeat", "type": "date", "required": False},
            {"name": "active", "type": "bool", "required": True},
        ]),
        
        # Goals collection
        ("goals", [
            {"name": "title", "type": "text", "required": True},
            {"name": "description", "type": "text", "required": True},
            {"name": "status", "type": "select", "required": True, "options": {"values": ["active", "paused", "completed", "cancelled"]}},
            {"name": "assigned_agents", "type": "json", "required": True},
            {"name": "tasks_per_day", "type": "number", "required": True},
            {"name": "priority", "type": "select", "required": True, "options": {"values": ["low", "medium", "high", "urgent"]}},
            {"name": "created_by", "type": "text", "required": True},
            {"name": "created_at", "type": "date", "required": True},
        ]),
        
        # Tasks collection
        ("tasks", [
            {"name": "title", "type": "text", "required": True},
            {"name": "description", "type": "text", "required": True},
            {"name": "status", "type": "select", "required": True, "options": {"values": ["backlog", "todo", "in_progress", "peer_review", "review", "approved", "done"]}},
            {"name": "goal_id", "type": "relation", "required": False, "options": {"collectionId": "goals", "cascadeDelete": False}},
            {"name": "assigned_to", "type": "text", "required": True},
            {"name": "created_by", "type": "text", "required": True},
            {"name": "reviewers", "type": "json", "required": False},
            {"name": "approvals", "type": "json", "required": False},
            {"name": "created_at", "type": "date", "required": True},
            {"name": "updated_at", "type": "date", "required": True},
            {"name": "blocked_reason", "type": "text", "required": False},
            {"name": "priority", "type": "select", "required": True, "options": {"values": ["low", "medium", "high", "urgent"]}},
        ]),
        
        # Comments collection
        ("comments", [
            {"name": "task_id", "type": "relation", "required": True, "options": {"collectionId": "tasks", "cascadeDelete": True}},
            {"name": "author", "type": "text", "required": True},
            {"name": "content", "type": "text", "required": True},
            {"name": "type", "type": "select", "required": True, "options": {"values": ["general", "feedback", "approval", "blocker", "handoff"]}},
            {"name": "mentions", "type": "json", "required": False},
            {"name": "created_at", "type": "date", "required": True},
        ]),
        
        # Documents collection (agent work output)
        ("documents", [
            {"name": "task_id", "type": "relation", "required": True, "options": {"collectionId": "tasks", "cascadeDelete": True}},
            {"name": "title", "type": "text", "required": True},
            {"name": "content", "type": "text", "required": True},
            {"name": "type", "type": "select", "required": True, "options": {"values": ["draft", "research", "final", "asset"]}},
            {"name": "author", "type": "text", "required": True},
            {"name": "version", "type": "number", "required": True},
            {"name": "created_at", "type": "date", "required": True},
        ]),
        
        # Activity logs
        ("activity_logs", [
            {"name": "agent", "type": "text", "required": True},
            {"name": "action", "type": "text", "required": True},
            {"name": "task_id", "type": "text", "required": False},
            {"name": "details", "type": "text", "required": False},
            {"name": "timestamp", "type": "date", "required": True},
        ]),
        
        # Notifications
        ("notifications", [
            {"name": "recipient", "type": "text", "required": True},
            {"name": "type", "type": "select", "required": True, "options": {"values": ["task_ready", "task_blocked", "review_needed", "approval_needed", "mention"]}},
            {"name": "message", "type": "text", "required": True},
            {"name": "task_id", "type": "text", "required": False},
            {"name": "read", "type": "bool", "required": True},
            {"name": "created_at", "type": "date", "required": True},
        ]),
    ]
    
    print("\n🗄️ Creating collections:\n")
    for name, schema in collections:
        create_collection(token, name, schema)
    
    print("\n✅ Database setup complete!\n")

if __name__ == "__main__":
    main()
