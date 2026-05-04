#!/usr/bin/env python3
"""
Sandor Clegane - The Critic
Brutally honest content reviews with LLM intelligence.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import SandorWorker

class SandorCleganeSkill:
    """OpenClaw Skill Wrapper for Sandor Clegane"""
    
    def __init__(self):
        self.worker = SandorWorker()
        self.llm_enabled = self.worker.llm_enabled
    
    def review_content(self, content: str, content_type: str = "general",
                      use_llm: bool = True) -> dict:
        """
        Review content with brutal honesty.
        
        Args:
            content: Content to review
            content_type: twitter, blog, email, landing_page
            use_llm: Use LLM for intelligent critique
            
        Returns:
            dict: Review with verdict and feedback
        """
        if use_llm and self.llm_enabled and len(content) > 200:
            review = self.worker._call_openrouter_critique(content, content_type)
            if review:
                mode = "llm_critique"
            else:
                review = self.worker._brutal_review_rules(content, content_type)
                mode = "rules_fallback"
        else:
            review = self.worker._brutal_review_rules(content, content_type)
            mode = "rules"
        
        return {
            "approved": review["approved"],
            "comment": review["comment"],
            "mode": mode,
            "llm_available": self.llm_enabled,
            "llm_used": mode == "llm_critique",
            "content_type": content_type,
            "word_count": len(content.split()),
            "critic": "sandor-clegane"
        }
    
    def check_hook(self, opening: str) -> dict:
        """
        Specifically check if the hook/opening is strong.
        
        Args:
            opening: First sentence or paragraph
            
        Returns:
            dict: Hook analysis
        """
        weak_patterns = ["this is", "we are", "our company", "i want to tell you",
                        "today we", "we're excited", "introducing"]
        
        is_weak = any(p in opening.lower() for p in weak_patterns)
        
        if self.llm_enabled:
            # Get AI assessment
            import requests
            api_key = os.getenv("OPENROUTER_API_KEY")
            model = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet")
            
            prompt = f'''Rate this opening line for a marketing piece:
"{opening}"

Rate 1-10 and explain why. Is it scroll-stopping? Would you keep reading?
Be brutally honest.'''
            
            try:
                response = requests.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": prompt}],
                        "max_tokens": 500
                    }
                )
                if response.status_code == 200:
                    ai_feedback = response.json()["choices"][0]["message"]["content"]
                else:
                    ai_feedback = None
            except:
                ai_feedback = None
        else:
            ai_feedback = None
        
        return {
            "opening": opening,
            "is_weak": is_weak,
            "rule_based_warning": "Weak opening detected" if is_weak else "Opening passes basic check",
            "ai_feedback": ai_feedback,
            "suggestions": [
                "Start with a surprising fact or statistic",
                "Ask a provocative question",
                "Make a bold claim that demands attention",
                "Tell a micro-story"
            ] if is_weak else []
        }
    
    def check_buzzwords(self, content: str) -> dict:
        """
        Check for marketing buzzwords and jargon.
        
        Args:
            content: Content to check
            
        Returns:
            dict: List of buzzwords found
        """
        buzzword_list = {
            "innovative": "Overused, vague",
            "disruptive": "Prove the disruption",
            "groundbreaking": "Show, don't tell",
            "revolutionary": "Too strong without proof",
            "cutting-edge": "Meaningless without specifics",
            "world-class": "Compared to what?",
            "industry-leading": "Says who?",
            "synergy": "Corporate nonsense",
            "paradigm": "Just don't",
            "leverage": "Use 'use'",
            "best-in-class": "Prove it"
        }
        
        found = []
        for word, reason in buzzword_list.items():
            if word in content.lower():
                found.append({"word": word, "issue": reason})
        
        return {
            "buzzwords_found": found,
            "count": len(found),
            "has_buzzwords": len(found) > 0,
            "verdict": "Clean" if len(found) == 0 else f"{len(found)} buzzwords detected",
            "recommendation": "Replace with specific proof points" if len(found) > 0 else "Good - no buzzwords detected"
        }
    
    def get_critique_style(self) -> dict:
        """Get information about Sandor's critique style."""
        return {
            "personality": "Brutally honest, no filter",
            "approach": "Specific actionable feedback",
            "checks": [
                "Hook strength",
                "Buzzwords/jargon",
                "Clarity of message",
                "Specific proof (not vague claims)",
                "Call-to-action presence",
                "Tone (human vs corporate)",
                "Active vs passive voice"
            ],
            "llm_available": self.llm_enabled,
            "llm_provider": "OpenRouter" if self.llm_enabled else None
        }


# Tool functions
def review_content(content: str, content_type: str = "general", use_llm: bool = True):
    """Review content with brutal honesty."""
    skill = SandorCleganeSkill()
    return skill.review_content(content, content_type, use_llm)

def check_hook(opening: str):
    """Check if the hook/opening is strong."""
    skill = SandorCleganeSkill()
    return skill.check_hook(opening)

def check_buzzwords(content: str):
    """Check for buzzwords."""
    skill = SandorCleganeSkill()
    return skill.check_buzzwords(content)

def get_critique_style():
    """Get critique style info."""
    skill = SandorCleganeSkill()
    return skill.get_critique_style()


if __name__ == "__main__":
    skill = SandorCleganeSkill()
    print("🗡️  Sandor Clegane - Critic Style:")
    print(skill.get_critique_style())
    print()
    
    # Test buzzword check
    test_content = "Our innovative solution is groundbreaking and world-class."
    print("Buzzword check:")
    print(skill.check_buzzwords(test_content))
