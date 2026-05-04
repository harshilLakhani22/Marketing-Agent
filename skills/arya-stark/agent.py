#!/usr/bin/env python3
"""
Arya Stark - Publisher/Executor
Publishes content to social platforms via Postiz.
"""

import os
import sys
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import AryaWorker

class AryaStarkSkill:
    """OpenClaw Skill Wrapper for Arya Stark"""
    
    def __init__(self):
        self.worker = AryaWorker()
        self.postiz_url = os.getenv("POSTIZ_URL", "http://localhost:4200")
        self.postiz_api_key = os.getenv("POSTIZ_API_KEY")
    
    def publish_to_twitter(self, content: str, thread: bool = False, 
                           schedule: str = None) -> dict:
        """
        Publish to Twitter via Postiz.
        
        Args:
            content: Content to publish
            thread: True for multi-tweet thread
            schedule: ISO timestamp to schedule (null = now)
            
        Returns:
            Publish result with URL
        """
        result = self.worker._post_via_postiz(content, ["twitter"])
        
        if result.get("success"):
            return {
                "success": True,
                "platform": "twitter",
                "url": result.get("url"),
                "post_id": result.get("post_id"),
                "message": "Executed. Published to Twitter.",
                "published_content": result.get("published_content", "")[:200]
            }
        else:
            return {
                "success": False,
                "platform": "twitter",
                "error": result.get("error", "Unknown error"),
                "message": "Execution failed."
            }
    
    def publish_to_linkedin(self, content: str, article_mode: bool = False) -> dict:
        """Publish to LinkedIn."""
        result = self.worker._post_via_postiz(content, ["linkedin"])
        
        if result.get("success"):
            return {
                "success": True,
                "platform": "linkedin",
                "url": result.get("url"),
                "message": "Executed. Published to LinkedIn."
            }
        else:
            return {
                "success": False,
                "platform": "linkedin",
                "error": result.get("error", "Unknown error")
            }
    
    def publish_multi_platform(self, content: str, 
                               platforms: list = None) -> dict:
        """
        Publish to multiple platforms at once.
        
        Args:
            content: Content to publish
            platforms: List of platforms (twitter, linkedin, threads, bluesky)
            
        Returns:
            Results for each platform
        """
        if platforms is None:
            platforms = ["twitter", "linkedin"]
        
        result = self.worker._post_via_postiz(content, platforms)
        
        if result.get("success"):
            return {
                "success": True,
                "platforms": platforms,
                "platforms_posted": result.get("platforms_posted", platforms),
                "url": result.get("url"),
                "message": f"Executed. Published to {', '.join(platforms)}."
            }
        else:
            return {
                "success": False,
                "platforms": platforms,
                "error": result.get("error", "Unknown error")
            }
    
    def publish_content(self, content: str, platform: str = "auto") -> dict:
        """
        Auto-detect platform and publish.
        
        Args:
            content: Content to publish
            platform: auto, twitter, linkedin, blog, email
            
        Returns:
            Publish result
        """
        if platform == "auto":
            # Detect from content length and format
            if len(content) < 300:
                platforms = ["twitter"]
            elif "Subject:" in content:
                platforms = ["email"]
            elif "# " in content and len(content) > 1000:
                platforms = ["linkedin", "twitter"]
            else:
                platforms = ["twitter", "linkedin"]
        else:
            platforms = [platform]
        
        return self.publish_multi_platform(content, platforms)
    
    def extract_and_publish(self, task_id: str, platform: str = "auto") -> dict:
        """
        Fetch content from task and publish.
        
        Args:
            task_id: Task ID to fetch content from
            platform: Target platform(s)
            
        Returns:
            Publish result
        """
        import requests
        
        pb_url = os.getenv("POCKETBASE_URL", "http://localhost:8090")
        
        try:
            # Get token
            r = requests.post(f"{pb_url}/api/admins/auth-with-password", json={
                "identity": "admin@marketing-hq.local",
                "password": "changeme123"
            })
            token = r.json()["token"]
            
            # Fetch document
            headers = {"Authorization": f"Bearer {token}"}
            r = requests.get(
                f"{pb_url}/api/collections/documents/records",
                headers=headers,
                params={
                    "filter": f'task_id="{task_id}"',
                    "sort": "-created",
                    "limit": 1
                }
            )
            
            if r.status_code == 200:
                docs = r.json().get("items", [])
                if docs:
                    content = docs[0].get("content", "")
                    return self.publish_content(content, platform)
                else:
                    return {"error": "No content found for task"}
            else:
                return {"error": "Failed to fetch task"}
                
        except Exception as e:
            return {"error": str(e)}
    
    def get_platforms(self) -> dict:
        """List available publishing platforms."""
        return {
            "available_platforms": [
                "twitter", "linkedin", "threads", "bluesky",
                "instagram", "tiktok", "youtube", "discord", "github"
            ],
            "requires_postiz": True,
            "postiz_connected": bool(self.postiz_api_key),
            "note": "Platforms available depend on Postiz configuration"
        }


# Tool functions
def publish_to_twitter(content: str, thread: bool = False):
    """Publish content to Twitter."""
    skill = AryaStarkSkill()
    return skill.publish_to_twitter(content, thread)

def publish_to_linkedin(content: str):
    """Publish content to LinkedIn."""
    skill = AryaStarkSkill()
    return skill.publish_to_linkedin(content)

def publish_multi_platform(content: str, platforms: list = None):
    """Publish to multiple platforms."""
    skill = AryaStarkSkill()
    return skill.publish_multi_platform(content, platforms)

def get_platforms():
    """List available platforms."""
    skill = AryaStarkSkill()
    return skill.get_platforms()


if __name__ == "__main__":
    skill = AryaStarkSkill()
    print(skill.get_platforms())
