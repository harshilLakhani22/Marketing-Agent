#!/usr/bin/env python3
"""
Tyrion Lannister - Content Writer
Creates marketing copy with wit and conversion in mind using LLM.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import TyrionWorker

class TyrionLannisterSkill:
    """OpenClaw Skill Wrapper for Tyrion Lannister"""
    
    def __init__(self):
        self.worker = TyrionWorker()
        self.llm_enabled = self.worker.llm_enabled
    
    def write_twitter_thread(self, topic: str, angle: str = "contrarian", 
                             num_tweets: int = 10, use_llm: bool = True) -> dict:
        """Write a viral Twitter thread."""
        brief = f"Write a {angle} Twitter thread about: {topic}. {num_tweets} tweets."
        
        if use_llm and self.llm_enabled:
            content = self.worker._write_twitter_intelligent(brief)
            mode = "llm_generated"
            model = os.getenv("OPENROUTER_MODEL", "claude-3.5-sonnet")
        else:
            content = self.worker._write_twitter_content(brief)
            mode = "template"
            model = "none"
        
        return {
            "content": content,
            "platform": "twitter",
            "topic": topic,
            "angle": angle,
            "mode": mode,
            "model": model,
            "llm_available": self.llm_enabled,
            "llm_used": use_llm and self.llm_enabled,
            "author": "tyrion-lannister"
        }
    
    def write_blog_post(self, title: str, topic: str, tone: str = "witty",
                        use_llm: bool = True) -> dict:
        """Write a blog post with proper structure."""
        brief = f"Write a blog post titled '{title}' about {topic}. Tone: {tone}."
        
        if use_llm and self.llm_enabled:
            content = self.worker._write_blog_intelligent(brief)
            mode = "llm_generated"
            model = os.getenv("OPENROUTER_MODEL", "claude-3.5-sonnet")
        else:
            content = self.worker._write_blog_post(brief)
            mode = "template"
            model = "none"
        
        return {
            "title": title,
            "content": content,
            "topic": topic,
            "tone": tone,
            "mode": mode,
            "model": model,
            "format": "blog_post",
            "word_count": len(content.split()),
            "author": "tyrion-lannister"
        }
    
    def write_email(self, subject_line: str = None, purpose: str = "announcement",
                    audience: str = "general", cta: str = None, use_llm: bool = True) -> dict:
        """Compose a marketing email."""
        brief = f"Write {purpose} email for {audience}."
        if cta:
            brief += f" CTA: {cta}"
        
        if use_llm and self.llm_enabled:
            content = self.worker._write_email_intelligent(brief)
            mode = "llm_generated"
            model = os.getenv("OPENROUTER_MODEL", "claude-3.5-sonnet")
        else:
            content = self.worker._write_email(brief)
            mode = "template"
            model = "none"
        
        lines = content.split('\n')
        subject = subject_line or "Email from AgentPlace"
        for line in lines:
            if line.startswith('Subject:'):
                subject = line.replace('Subject:', '').strip()
                break
        
        return {
            "subject": subject,
            "body": content,
            "purpose": purpose,
            "audience": audience,
            "cta": cta,
            "mode": mode,
            "model": model,
            "author": "tyrion-lannister"
        }
    
    def write_landing_page(self, product: str, key_benefit: str,
                          target_audience: str = "general", use_llm: bool = True) -> dict:
        """Create landing page copy."""
        brief = f"Landing page for {product}. Key benefit: {key_benefit}. Target: {target_audience}."
        
        if use_llm and self.llm_enabled:
            content = self.worker._write_landing_intelligent(brief)
            mode = "llm_generated"
            model = os.getenv("OPENROUTER_MODEL", "claude-3.5-sonnet")
        else:
            content = self.worker._write_landing_page(brief)
            mode = "template"
            model = "none"
        
        return {
            "product": product,
            "content": content,
            "key_benefit": key_benefit,
            "target_audience": target_audience,
            "mode": mode,
            "model": model,
            "sections": ["Hero", "Problem", "Solution", "Social Proof", "CTA"],
            "author": "tyrion-lannister"
        }
    
    def get_llm_status(self) -> dict:
        """Check LLM availability and configuration."""
        import os
        
        openrouter_key = bool(os.getenv("OPENROUTER_API_KEY"))
        current_model = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet (default)")
        
        return {
            "llm_available": self.llm_enabled,
            "provider": "OpenRouter",
            "configured": openrouter_key,
            "current_model": current_model,
            "model_options": {
                "recommended": "anthropic/claude-3.5-sonnet",
                "creative": "anthropic/claude-3-opus",
                "fast": "openai/gpt-4o-mini",
                "free": "meta-llama/llama-3.1-8b-instruct:free"
            },
            "content_types": ["twitter", "blog", "email", "landing_page"],
            "fallback_to_template": True
        }


# Tool functions
def write_twitter_thread(topic: str, angle: str = "contrarian", 
                         num_tweets: int = 10, use_llm: bool = True):
    """Write a Twitter thread."""
    skill = TyrionLannisterSkill()
    return skill.write_twitter_thread(topic, angle, num_tweets, use_llm)

def write_blog_post(title: str, topic: str, tone: str = "witty", use_llm: bool = True):
    """Write a blog post."""
    skill = TyrionLannisterSkill()
    return skill.write_blog_post(title, topic, tone, use_llm)

def write_email(subject_line: str = None, purpose: str = "announcement",
                audience: str = "general", cta: str = None, use_llm: bool = True):
    """Write a marketing email."""
    skill = TyrionLannisterSkill()
    return skill.write_email(subject_line, purpose, audience, cta, use_llm)

def write_landing_page(product: str, key_benefit: str, target_audience: str = "general", 
                       use_llm: bool = True):
    """Write landing page copy."""
    skill = TyrionLannisterSkill()
    return skill.write_landing_page(product, key_benefit, target_audience, use_llm)

def get_llm_status():
    """Check LLM status."""
    skill = TyrionLannisterSkill()
    return skill.get_llm_status()


if __name__ == "__main__":
    skill = TyrionLannisterSkill()
    print("🍷 Tyrion Lannister - LLM Status:")
    print(skill.get_llm_status())
