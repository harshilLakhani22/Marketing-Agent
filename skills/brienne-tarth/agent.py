#!/usr/bin/env python3
"""
Brienne of Tarth - SEO Guardian
Ensures content meets SEO standards with intelligent analysis.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import BrienneWorker

class BrienneTarthSkill:
    """OpenClaw Skill Wrapper for Brienne of Tarth"""
    
    def __init__(self):
        self.worker = BrienneWorker()
        self.llm_enabled = self.worker.llm_enabled
    
    def check_seo(self, content: str, content_type: str = "blog",
                  use_llm: bool = True) -> dict:
        """
        Comprehensive SEO review of content.
        
        Args:
            content: Content to review
            content_type: blog, landing_page, product_page
            use_llm: Use LLM for enhanced analysis
            
        Returns:
            dict: SEO review with score and recommendations
        """
        if use_llm and self.llm_enabled and len(content) > 300:
            review = self.worker._seo_review_intelligent(content, content_type)
            if review.get("mode") == "llm_enhanced":
                mode = "llm_enhanced"
            else:
                mode = review.get("mode", "rules")
        else:
            review = self.worker._seo_review_rules(content)
            mode = "rules"
        
        return {
            "approved": review["approved"],
            "comment": review["comment"],
            "mode": mode,
            "llm_available": self.llm_enabled,
            "llm_used": mode in ["llm_enhanced", "llm"],
            "content_type": content_type,
            "word_count": len(content.split()),
            "seo_score": review.get("seo_score", None)
        }
    
    def analyze_structure(self, content: str) -> dict:
        """
        Analyze content structure (headers, length, readability).
        
        Args:
            content: Content to analyze
            
        Returns:
            dict: Structure analysis
        """
        h1_count = content.lower().count("# ")
        h2_count = content.lower().count("## ")
        h3_count = content.lower().count("### ")
        word_count = len(content.split())
        
        sentences = content.split('.')
        avg_sentence_length = word_count / max(len(sentences), 1)
        
        paragraphs = [p for p in content.split('\n\n') if p.strip()]
        avg_paragraph_length = word_count / max(len(paragraphs), 1)
        
        return {
            "headers": {
                "h1": h1_count,
                "h2": h2_count,
                "h3": h3_count,
                "structure_score": "good" if (h1_count == 1 and h2_count >= 2) else "needs_improvement"
            },
            "length": {
                "word_count": word_count,
                "status": "thin" if word_count < 300 else "adequate" if word_count < 600 else "good"
            },
            "readability": {
                "avg_sentence_length": round(avg_sentence_length, 1),
                "avg_paragraph_length": round(avg_paragraph_length, 1),
                "status": "hard" if avg_sentence_length > 25 else "moderate" if avg_sentence_length > 20 else "easy"
            },
            "links": {
                "external": content.count("http"),
                "internal": content.count("](") - content.count("http")
            },
            "images": content.count("!["),
            "lists": content.count("- ") + content.count("* ") + content.count("1. ")
        }
    
    def suggest_meta_tags(self, content: str, target_keyword: str = "") -> dict:
        """
        Suggest title tag and meta description.
        
        Args:
            content: Content to analyze
            target_keyword: Primary target keyword
            
        Returns:
            dict: Title and meta suggestions
        """
        # Extract first H1 or first sentence for title base
        lines = content.split('\n')
        h1 = ""
        for line in lines:
            if line.startswith('# '):
                h1 = line.replace('# ', '').strip()
                break
        
        if not h1 and lines:
            h1 = lines[0][:60]
        
        # Create suggestions
        title_suggestions = [
            h1[:60] if len(h1) <= 60 else h1[:57] + "...",
        ]
        
        if target_keyword and target_keyword not in h1.lower():
            title_suggestions.append(f"{h1[:50]} | {target_keyword.title()}"[:60])
        
        # Create meta description from first paragraph
        first_para = ""
        for line in lines[1:]:
            if line.strip() and not line.startswith('#'):
                first_para = line.strip()
                break
        
        meta_desc = first_para[:155] if len(first_para) <= 155 else first_para[:152] + "..."
        
        return {
            "title_tag": {
                "suggestions": title_suggestions,
                "length": len(title_suggestions[0]),
                "max_length": 60
            },
            "meta_description": {
                "suggestion": meta_desc,
                "length": len(meta_desc),
                "max_length": 155
            },
            "target_keyword": target_keyword or "Not specified",
            "recommendations": [
                "Include target keyword in first 100 words",
                "Use keyword in at least one H2",
                "Add keyword to image alt text if relevant"
            ] if target_keyword else ["Specify target keyword for better optimization"]
        }
    
    def check_keyword_usage(self, content: str, keyword: str) -> dict:
        """
        Check keyword usage and density.
        
        Args:
            content: Content to check
            keyword: Target keyword
            
        Returns:
            dict: Keyword analysis
        """
        if not keyword:
            return {"error": "No keyword provided"}
        
        content_lower = content.lower()
        keyword_lower = keyword.lower()
        
        word_count = len(content.split())
        keyword_count = content_lower.count(keyword_lower)
        
        # Calculate density
        density = (keyword_count / word_count * 100) if word_count > 0 else 0
        
        # Check positions
        in_first_100 = keyword_lower in ' '.join(content_lower.split()[:100])
        in_h1 = keyword_lower in content.split('\n')[0].lower() if content else False
        in_h2 = any(keyword_lower in line.lower() for line in content.split('\n') if line.startswith('## '))
        
        return {
            "keyword": keyword,
            "count": keyword_count,
            "word_count": word_count,
            "density": f"{density:.2f}%",
            "status": "optimal" if 1 <= density <= 2.5 else "low" if density < 1 else "high",
            "positions": {
                "first_100_words": in_first_100,
                "in_h1": in_h1,
                "in_h2": in_h2
            },
            "recommendations": [
                "Add to first paragraph" if not in_first_100 else None,
                "Add to H1 if not present" if not in_h1 else None,
                "Add to at least one H2" if not in_h2 else None,
                "Reduce usage (possible stuffing)" if density > 2.5 else None
            ]
        }
    
    def get_seo_standards(self) -> dict:
        """Get SEO standards checklist."""
        return {
            "technical_seo": [
                "One H1 tag per page",
                "At least 2 H2 tags",
                "Descriptive H3s for subsections",
                "SEO-friendly URL (60 chars max)",
                "Title tag (60 chars max)",
                "Meta description (155 chars max)",
                "Image alt text for all images",
                "External links to authoritative sources",
                "Internal links to related content"
            ],
            "content_quality": [
                "Minimum 600 words for blog posts",
                "Target keyword in first 100 words",
                "Keyword density 1-2.5%",
                "Average sentence length <20 words",
                "Scannable with bullet points",
                "Bold text for key points",
                "Active voice preferred",
                "Unique value proposition"
            ],
            "llm_available": self.llm_enabled,
            "enhanced_analysis": "AI-powered SEO scoring when LLM configured"
        }


# Tool functions
def check_seo(content: str, content_type: str = "blog", use_llm: bool = True):
    """Comprehensive SEO review."""
    skill = BrienneTarthSkill()
    return skill.check_seo(content, content_type, use_llm)

def analyze_structure(content: str):
    """Analyze content structure."""
    skill = BrienneTarthSkill()
    return skill.analyze_structure(content)

def suggest_meta_tags(content: str, target_keyword: str = ""):
    """Suggest title and meta description."""
    skill = BrienneTarthSkill()
    return skill.suggest_meta_tags(content, target_keyword)

def check_keyword_usage(content: str, keyword: str):
    """Check keyword usage."""
    skill = BrienneTarthSkill()
    return skill.check_keyword_usage(content, keyword)

def get_seo_standards():
    """Get SEO standards."""
    skill = BrienneTarthSkill()
    return skill.get_seo_standards()


if __name__ == "__main__":
    skill = BrienneTarthSkill()
    print("⚔️  Brienne of Tarth - SEO Standards:")
    print(skill.get_seo_standards())
