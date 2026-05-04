#!/usr/bin/env python3
"""
Varys - Researcher
Gathers intelligence on competitors, markets, and customers.
"""

import os
import sys
import subprocess
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import VarysWorker

class VarysSkill:
    """OpenClaw Skill Wrapper for Varys"""
    
    def __init__(self):
        self.worker = VarysWorker()
        # Path to nicheiq scraper - relative from marketing-hq
        self.scraper_path = Path(__file__).parent.parent.parent.parent / "nicheiq" / "scraper"
    
    def research_competitors(self, industry: str, competitor_urls: list = None) -> dict:
        """
        Research competitor landscape with REAL web scraping.
        
        Args:
            industry: Industry to research (e.g., "AI agents")
            competitor_urls: List of competitor URLs to scrape for real data
            
        Returns:
            dict: Competitor intelligence report
        """
        # If URLs provided, do REAL scraping
        if competitor_urls:
            report = self.worker._scrape_real_competitors(industry, competitor_urls)
            mode = "live_scraping"
            confidence = "high"
        else:
            # Fall back to template mode
            report = self.worker._template_competitor_report(industry)
            mode = "template"
            confidence = "medium"
        
        return {
            "report": report,
            "industry": industry,
            "sources": competitor_urls or ["template-based"],
            "mode": mode,
            "confidence": confidence,
            "data_freshness": "real-time" if competitor_urls else "simulated"
        }
    
    def scrape_url(self, url: str) -> dict:
        """
        Scrape a single URL for intelligence.
        
        Args:
            url: URL to scrape
            
        Returns:
            dict: Scraped data
        """
        try:
            # Use requests + BeautifulSoup for simple scraping
            import requests
            from bs4 import BeautifulSoup
            import re
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=30, verify=False)
            # Suppress SSL warning
            import urllib3
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract title
            title = soup.title.string if soup.title else 'No title'
            
            # Extract description
            desc_meta = soup.find('meta', attrs={'name': 'description'})
            description = desc_meta['content'] if desc_meta else ''
            
            if not description:
                desc_meta = soup.find('meta', attrs={'property': 'og:description'})
                description = desc_meta['content'] if desc_meta else ''
            
            # Get text content for analysis
            text_content = soup.get_text(separator=' ', strip=True)
            
            # Extract pricing
            pricing = self.worker._extract_pricing(text_content)
            
            # Extract headlines (h1, h2)
            headlines = []
            for h in soup.find_all(['h1', 'h2']):
                text = h.get_text(strip=True)
                if 10 < len(text) < 150:
                    headlines.append(text)
            
            return {
                "success": True,
                "url": url,
                "title": title,
                "description": description,
                "pricing_found": pricing if pricing else 'No pricing found',
                "headlines": headlines[:5],
                "content_preview": text_content[:500],
                "method": "requests+bs4"
            }
                
        except Exception as e:
            return {
                "success": False,
                "url": url,
                "error": str(e)
            }
    
    def analyze_sentiment(self, topic: str, sources: list = None) -> dict:
        """
        Analyze customer sentiment from Reddit/reviews.
        
        Args:
            topic: Topic to analyze (e.g., "AI agent pricing")
            sources: Data sources to use
            
        Returns:
            dict: Sentiment analysis report
        """
        content = self.worker._research_customer_sentiment(topic)
        
        return {
            "report": content,
            "topic": topic,
            "sources_analyzed": sources or ["reddit", "reviews", "social"],
            "sentiment": "mixed",  # Would be calculated from real data
            "mode": "template"
        }
    
    def track_trends(self, market: str, timeframe: str = "6months") -> dict:
        """
        Track market trends.
        
        Args:
            market: Market to track (e.g., "AI agents")
            timeframe: Analysis timeframe
            
        Returns:
            dict: Market trends report
        """
        content = self.worker._research_market_trends(market)
        
        return {
            "report": content,
            "market": market,
            "timeframe": timeframe,
            "trends_identified": 3,
            "mode": "template"
        }
    
    def extract_pricing(self, content: str) -> list:
        """
        Extract pricing mentions from content.
        
        Args:
            content: Text content to analyze
            
        Returns:
            list: Pricing patterns found
        """
        import re
        
        patterns = [
            r'\$\d+/month',
            r'\$\d+/mo',
            r'\$\d+/year',
            r'\$\d+ per month',
            r'\$\d+ per user',
            r'free trial',
            r'starting at \$\d+'
        ]
        
        found = []
        for pattern in patterns:
            matches = re.findall(pattern, content.lower())
            found.extend(matches)
        
        return list(set(found))


# Tool functions for OpenClaw
def research_competitors(industry: str, competitor_urls: list = None):
    """Research competitors with real web scraping."""
    skill = VarysSkill()
    return skill.research_competitors(industry, competitor_urls)

def scrape_url(url: str):
    """Scrape a single URL for intelligence."""
    skill = VarysSkill()
    return skill.scrape_url(url)

def analyze_sentiment(topic: str, sources: list = None):
    """Analyze customer sentiment."""
    skill = VarysSkill()
    return skill.analyze_sentiment(topic, sources)

def track_trends(market: str, timeframe: str = "6months"):
    """Track market trends."""
    skill = VarysSkill()
    return skill.track_trends(market, timeframe)

def extract_pricing(content: str):
    """Extract pricing from content."""
    skill = VarysSkill()
    return skill.extract_pricing(content)


if __name__ == "__main__":
    # Test real scraping
    skill = VarysSkill()
    
    # Test with a real URL
    print("Testing URL scraping...")
    result = skill.scrape_url("https://github.com")
    print(f"Success: {result.get('success')}")
    print(f"Title: {result.get('title')}")
    print(f"Pricing found: {result.get('pricing_found')}")
