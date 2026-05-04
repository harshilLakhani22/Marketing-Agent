#!/usr/bin/env python3
"""
Sansa Stark - Designer
Creates design briefs and visual concepts.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import SansaWorker

class SansaStarkSkill:
    """OpenClaw Skill Wrapper for Sansa Stark"""
    
    def __init__(self):
        self.worker = SansaWorker()
    
    def create_design_brief(self, title: str, description: str, brand_tone: str = "professional") -> dict:
        """Create a detailed design brief."""
        brief = self.worker._create_design_brief(title, description)
        
        return {
            "title": title,
            "description": description,
            "brand_tone": brand_tone,
            "content": brief,
            "deliverables": [
                "Color palette specifications",
                "Typography guidelines",
                "Layout specifications",
                "Asset requirements",
                "Accessibility standards"
            ],
            "author": "sansa-stark",
            "mode": "design_brief"
        }
    
    def visual_concepts(self, project: str, mood: str, deliverables: list = None) -> dict:
        """Generate visual direction and mood board concepts."""
        if deliverables is None:
            deliverables = ["hero images", "social graphics"]
        
        concepts = f"""# Visual Concepts: {project}

## Mood Direction
{mood}

## Visual Hierarchy
1. **Primary Focus** - Brand message, clear and bold
2. **Secondary Elements** - Supporting visuals, subtle
3. **Call-to-Action** - High contrast, centered

## Color Psychology
- Based on mood: {mood}
- Emotional impact: Trust, energy, professionalism

## Recommended Approach
- Clean, uncluttered layouts
- Strong visual hierarchy
- Consistent brand elements
- Accessible contrast ratios

## Deliverables
{chr(10).join(f'- {d}' for d in deliverables)}
"""
        
        return {
            "project": project,
            "mood": mood,
            "concepts": concepts,
            "deliverables": deliverables,
            "author": "sansa-stark",
            "mode": "visual_concepts"
        }
    
    def create_brand_guidelines(self, brand_name: str, personality: list = None) -> dict:
        """Create brand guidelines document."""
        if personality is None:
            personality = ["professional", "trustworthy"]
        
        guidelines = f"""# Brand Guidelines: {brand_name}

## Brand Personality
{', '.join(personality)}

## Color Palette
- **Primary:** #2D5A7B (Trust, professionalism)
- **Secondary:** #E8927C (Warmth, energy)
- **Accent:** #F4D03F (Attention, highlights)
- **Neutral:** #F8F9FA (Backgrounds)

## Typography
- **Headlines:** Inter Bold, 32-48px
- **Body:** Inter Regular, 16px, line-height 1.6
- **Captions:** Inter Light, 14px

## Voice & Tone
- Clear and direct
- Professional but approachable
- Value-focused

## Visual Standards
- WCAG 2.1 AA compliant
- Consistent spacing (8px grid)
- Border radius: 4px (subtle), 8px (cards)
"""
        
        return {
            "brand_name": brand_name,
            "personality": personality,
            "guidelines": guidelines,
            "author": "sansa-stark",
            "mode": "brand_guidelines"
        }
    
    def review_visual_consistency(self, design_description: str) -> dict:
        """Review designs for brand alignment."""
        issues = []
        
        # Simple keyword-based checks
        desc_lower = design_description.lower()
        
        if "clutter" in desc_lower or "busy" in desc_lower:
            issues.append("Visual clutter detected - simplify layout")
        if "font" in desc_lower and len([w for w in desc_lower.split() if "font" in w]) > 3:
            issues.append("Too many fonts - limit to 2-3 maximum")
        if "color" in desc_lower and len([w for w in desc_lower.split() if "color" in w]) > 5:
            issues.append("Color palette may be too complex")
        
        return {
            "design_description": design_description[:100],
            "issues": issues,
            "approved": len(issues) == 0,
            "feedback": "Brand consistency maintained." if len(issues) == 0 else f"Issues found: {', '.join(issues)}",
            "author": "sansa-stark",
            "mode": "consistency_review"
        }

if __name__ == "__main__":
    skill = SansaStarkSkill()
    result = skill.create_design_brief("Landing Page", "Hero section for product launch")
    print(result)
