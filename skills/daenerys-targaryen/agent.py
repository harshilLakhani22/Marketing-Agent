#!/usr/bin/env python3
"""
Daenerys Targaryen - Strategist
Creates campaign strategies and positioning with LLM integration.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import DaenerysWorker

class DaenerysTargaryenSkill:
    """OpenClaw Skill Wrapper for Daenerys Targaryen"""
    
    def __init__(self):
        self.worker = DaenerysWorker()
        self.llm_enabled = self.worker.llm_enabled
    
    def create_strategy(self, title: str, description: str, use_llm: bool = True,
                        budget_hint: int = None, timeline_weeks: int = 12) -> dict:
        """
        Create comprehensive campaign strategy.
        
        Args:
            title: Campaign title
            description: Campaign description
            use_llm: Use LLM if available (default: True)
            budget_hint: Suggested budget for recommendations
            timeline_weeks: Campaign duration in weeks
            
        Returns:
            dict: Strategy document with metadata
        """
        # Check if LLM should be used
        if use_llm and self.llm_enabled:
            # Build enhanced prompt with hints
            enhanced_description = description
            if budget_hint:
                enhanced_description += f"\n\nSuggested budget: ${budget_hint:,}"
            if timeline_weeks:
                enhanced_description += f"\nCampaign duration: {timeline_weeks} weeks"
            
            strategy = self.worker._generate_strategy_with_llm(title, enhanced_description)
            mode = "llm_generated"
            model = "claude-3-sonnet" if os.getenv("ANTHROPIC_API_KEY") else "gpt-4"
            confidence = "high"
        else:
            # Use template mode
            strategy = self.worker._create_strategy_template(title, description)
            mode = "template"
            model = "none"
            confidence = "medium"
        
        return {
            "strategy": strategy,
            "title": title,
            "mode": mode,
            "model": model,
            "llm_available": self.llm_enabled,
            "llm_used": use_llm and self.llm_enabled,
            "confidence": confidence,
            "sections": 10,
            "includes": [
                "Positioning Statement",
                "Campaign Objectives", 
                "Target Audience",
                "Messaging Hierarchy",
                "Channel Strategy",
                "Content Calendar",
                "Success Metrics",
                "Risk Assessment",
                "Timeline",
                "Budget Recommendation"
            ]
        }
    
    def analyze_positioning(self, product: str, target_audience: str,
                           competitors: list = None, differentiator: str = None) -> dict:
        """
        Analyze competitive positioning.
        
        Args:
            product: Product name
            target_audience: Who it's for
            competitors: List of competitor names
            differentiator: Key difference from competitors
            
        Returns:
            dict: Positioning analysis
        """
        if self.llm_enabled and competitors:
            # Use LLM for dynamic positioning
            prompt = f"""Analyze the positioning for {product}:

Target Audience: {target_audience}
Key Differentiator: {differentiator or "Not specified"}
Competitors: {', '.join(competitors)}

Create:
1. Positioning statement (For/Who/That/Unlike/We format)
2. Key messaging hierarchy (core message + 3 supporting)
3. Competitive advantages (3 specific points)
4. Market gap analysis (2-3 opportunities)

Format as markdown."""
            
            if os.getenv("ANTHROPIC_API_KEY"):
                analysis = self.worker._call_claude(prompt)
            else:
                analysis = self.worker._call_openai(prompt)
            
            mode = "llm_generated"
        else:
            # Template positioning
            analysis = f"""# Positioning Analysis: {product}

## Positioning Statement

**For** {target_audience}
**Who** [need/pain point]
**Our solution** is a [category]
**That** [key benefit]
**Unlike** {', '.join(competitors) if competitors else '[competitors]'}
**We** {differentiator or '[differentiation]'}

## Key Messaging

**Core Message:** [To be defined]

**Supporting Messages:**
1. [Benefit 1 with proof]
2. [Benefit 2 with proof]
3. [Benefit 3 with proof]

## Competitive Advantages
1. {differentiator or '[Key differentiator]'}
2. [Additional advantage]
3. [Additional advantage]

## Market Gaps
1. [Opportunity 1]
2. [Opportunity 2]

---
*Analysis by Daenerys Targaryen*
*Mode: Template (provide API key for AI-generated analysis)*
"""
            mode = "template"
        
        return {
            "analysis": analysis,
            "product": product,
            "target_audience": target_audience,
            "competitors": competitors,
            "mode": mode,
            "llm_used": self.llm_enabled and bool(competitors)
        }
    
    def get_llm_status(self) -> dict:
        """Check LLM availability and configuration."""
        import os
        
        openrouter_key = bool(os.getenv("OPENROUTER_API_KEY"))
        current_model = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet (default)")
        
        # Check if model is free tier
        free_models = [
            "huggingfaceh4/zephyr-7b-beta:free",
            "gryphe/mythomax-l2-13b:free",
            "meta-llama/llama-3.1-8b-instruct:free"
        ]
        is_free = any(fm in current_model for fm in free_models)
        
        return {
            "llm_available": self.llm_enabled,
            "provider": "OpenRouter",
            "configured": openrouter_key,
            "current_model": current_model,
            "is_free_tier": is_free,
            "model_options": {
                "recommended": "anthropic/claude-3.5-sonnet",
                "most_capable": "anthropic/claude-3-opus",
                "openai_alternative": "openai/gpt-4o",
                "open_source": "meta-llama/llama-3.1-405b",
                "free_options": [
                    "huggingfaceh4/zephyr-7b-beta:free",
                    "meta-llama/llama-3.1-8b-instruct:free"
                ]
            },
            "fallback_to_template": True,
            "setup_instructions": [
                "1. Get API key from https://openrouter.ai/keys",
                "2. Set OPENROUTER_API_KEY environment variable",
                "3. Optionally set OPENROUTER_MODEL to choose your model"
            ]
        }


# Tool functions for OpenClaw
def create_strategy(title: str, description: str, use_llm: bool = True,
                    budget_hint: int = None, timeline_weeks: int = 12):
    """Create campaign strategy."""
    skill = DaenerysTargaryenSkill()
    return skill.create_strategy(title, description, use_llm, budget_hint, timeline_weeks)

def analyze_positioning(product: str, target_audience: str,
                       competitors: list = None, differentiator: str = None):
    """Analyze competitive positioning."""
    skill = DaenerysTargaryenSkill()
    return skill.analyze_positioning(product, target_audience, competitors, differentiator)

def get_llm_status():
    """Check LLM status."""
    skill = DaenerysTargaryenSkill()
    return skill.get_llm_status()


if __name__ == "__main__":
    # Test
    skill = DaenerysTargaryenSkill()
    
    print("🐉 Daenerys Targaryen - LLM Status:")
    print(skill.get_llm_status())
    print()
    
    # Test strategy creation
    print("Creating strategy...")
    result = skill.create_strategy(
        title="AgentPlace Launch",
        description="Launch AI agent marketplace to developers",
        use_llm=False  # Will use template if no API key
    )
    print(f"Mode: {result['mode']}")
    print(f"Strategy preview: {result['strategy'][:500]}...")
