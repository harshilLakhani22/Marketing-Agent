#!/usr/bin/env python3
"""
Bronn - Growth Hacker
Unconventional tactics and real automation scripts.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import BronnWorker

class BronnSkill:
    """OpenClaw Skill Wrapper for Bronn"""
    
    def __init__(self):
        self.worker = BronnWorker()
        self.automation_available = self.worker.scraper_available
    
    def create_growth_plan(self, objective: str, target_audience: str = "",
                          platforms: list = None) -> dict:
        """
        Create growth hacking plan with real scripts.
        
        Args:
            objective: Growth objective
            target_audience: Who to target
            platforms: Target platforms
            
        Returns:
            dict: Growth plan with scripts
        """
        plan = self.worker._growth_hack_plan_intelligent(objective, target_audience)
        
        return {
            "plan": plan,
            "objective": objective,
            "target_audience": target_audience,
            "mode": "with_automation" if self.automation_available else "tactical",
            "scripts_included": self.automation_available,
            "deliverables": [
                "Reddit monitoring scripts (3 options)",
                "Competitor analysis script",
                "Email finder script",
                "Outreach templates",
                "Tactical playbook"
            ] if self.automation_available else [
                "Tactical playbook",
                "Manual process guide"
            ]
        }
    
    def generate_reddit_monitor(self, method: str = "rss", keywords: list = None,
                                subreddits: list = None, webhook_url: str = "") -> dict:
        """
        Generate Reddit monitoring script with 3 method options.
        
        Args:
            method: "rss" (easiest), "oldreddit" (scraper), "official" (api)
            keywords: Keywords to monitor
            subreddits: Subreddits to watch
            webhook_url: Discord/Slack webhook
            
        Returns:
            dict: Ready-to-use script
        """
        keywords = keywords or ['ai agents', 'automation']
        subreddits = subreddits or ['SaaS', 'Entrepreneur']
        
        scripts = {
            "rss": self._generate_rss_script(keywords, subreddits, webhook_url),
            "oldreddit": self._generate_oldreddit_script(keywords, subreddits, webhook_url),
            "official": self._generate_official_api_script(keywords, subreddits, webhook_url)
        }
        
        return scripts.get(method, scripts["rss"])
    
    def _generate_rss_script(self, keywords, subreddits, webhook_url):
        """Generate RSS feed monitoring script"""
        return {
            "script": f'''#!/usr/bin/env python3
# reddit_monitor_rss.py - RSS Feed Version (EASIEST)
# No API key needed!

import feedparser
import re
from datetime import datetime

# Configuration
KEYWORDS = {keywords}
SUBREDDITS = {subreddits}

def fetch_rss(subreddit):
    """Fetch RSS feed from subreddit"""
    url = f'https://www.reddit.com/r/{{subreddit}}/new/.rss'
    try:
        feed = feedparser.parse(url)
        return feed.entries
    except Exception as e:
        print(f"Error fetching r/{{subreddit}}: {{e}}")
        return []

def check_keywords(title, keywords):
    """Check if title contains any keyword"""
    title_lower = title.lower()
    return [kw for kw in keywords if kw in title_lower]

def main():
    all_opportunities = []
    
    for subreddit in SUBREDDITS:
        entries = fetch_rss(subreddit)
        
        for entry in entries[:50]:
            title = entry.title
            matched_keywords = check_keywords(title, KEYWORDS)
            
            if matched_keywords:
                link = entry.link
                clean_link = re.sub(r'\\?utm_source=.*$', '', link)
                
                all_opportunities.append({{
                    'title': title,
                    'url': clean_link,
                    'subreddit': subreddit,
                    'keywords': matched_keywords
                }})
    
    print(f"Found {{len(all_opportunities)}} opportunities:")
    for op in all_opportunities[:10]:
        print(f"\\n• {{op['title'][:80]}}...")
        print(f"  Matched: {{', '.join(op['keywords'])}}")
        print(f"  {{op['url']}}")

if __name__ == '__main__':
    main()
''',
            "filename": "reddit_monitor_rss.py",
            "description": "RSS Feed Monitor - No API key needed",
            "pros": ["No setup", "No rate limits", "Reliable"],
            "cons": ["Only titles", "No engagement data"],
            "setup_steps": ["1. pip install feedparser", "2. Run: python3 reddit_monitor_rss.py"],
            "expected_results": "5-15 opportunities/day"
        }
    
    def _generate_oldreddit_script(self, keywords, subreddits, webhook_url):
        """Generate Old.Reddit scraper script"""
        return {
            "script": f'''#!/usr/bin/env python3
# reddit_monitor_oldreddit.py - Old.Reddit Scraper
# More data but requires delays

import requests
import time
from bs4 import BeautifulSoup
from datetime import datetime

KEYWORDS = {keywords}
SUBREDDITS = {subreddits}
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

def fetch_old_reddit(subreddit):
    """Fetch posts from old.reddit.com"""
    url = f'https://old.reddit.com/r/{{subreddit}}/new/'
    headers = {{'User-Agent': USER_AGENT}}
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        posts = []
        entries = soup.find_all('div', class_='thing')
        
        for entry in entries:
            title_elem = entry.find('a', class_='title')
            if not title_elem:
                continue
            
            title = title_elem.get_text(strip=True)
            href = title_elem.get('href', '')
            full_url = f'https://old.reddit.com{{href}}' if href.startswith('/') else href
            
            score_elem = entry.find('div', class_='score likes')
            score = score_elem.get_text(strip=True) if score_elem else '0'
            
            posts.append({{
                'title': title,
                'url': full_url,
                'score': score,
                'subreddit': subreddit
            }})
        
        return posts
    except Exception as e:
        print(f"Error: {{e}}")
        return []

def main():
    print("🔍 Scraping old.reddit.com...")
    all_posts = []
    
    for subreddit in SUBREDDITS:
        print(f"Checking r/{{subreddit}}...")
        posts = fetch_old_reddit(subreddit)
        all_posts.extend(posts)
        time.sleep(3)  # BE NICE - Wait between requests
    
    # Filter by keywords
    opportunities = []
    for post in all_posts:
        title_lower = post['title'].lower()
        if any(kw in title_lower for kw in KEYWORDS):
            opportunities.append(post)
    
    print(f"\\n🎯 Found {{len(opportunities)}} opportunities:")
    for op in opportunities[:10]:
        print(f"\\n• {{op['title'][:80]}}...")
        print(f"  👍 {{op['score']}} | r/{{op['subreddit']}}")
        print(f"  {{op['url']}}")

if __name__ == '__main__':
    main()
''',
            "filename": "reddit_monitor_oldreddit.py",
            "description": "Old.Reddit Scraper - More data, needs delays",
            "pros": ["See scores/upvotes", "More post details", "No API key"],
            "cons": ["Requires BeautifulSoup", "Must add delays", "Can be blocked"],
            "setup_steps": [
                "1. pip install requests beautifulsoup4",
                "2. Run: python3 reddit_monitor_oldreddit.py",
                "⚠️  Add delays to avoid IP block"
            ],
            "expected_results": "5-15 opportunities/day with engagement data"
        }
    
    def _generate_official_api_script(self, keywords, subreddits, webhook_url):
        """Generate Official Reddit API script"""
        return {
            "script": f'''#!/usr/bin/env python3
# reddit_monitor_official.py - Official Reddit API
# Most reliable but requires setup

import praw
import os
from datetime import datetime, timedelta

# Configuration
KEYWORDS = {keywords}
SUBREDDITS = {subreddits}

def get_reddit_client():
    """Initialize Reddit API client"""
    return praw.Reddit(
        client_id=os.getenv('REDDIT_CLIENT_ID'),
        client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
        user_agent='MarketingHQ Bot v1.0',
        username=os.getenv('REDDIT_USERNAME'),
        password=os.getenv('REDDIT_PASSWORD')
    )

def monitor_subreddit(reddit, subreddit_name, keywords, hours=24):
    """Monitor a subreddit for keywords"""
    subreddit = reddit.subreddit(subreddit_name)
    opportunities = []
    
    for post in subreddit.new(limit=100):
        post_time = datetime.fromtimestamp(post.created_utc)
        if datetime.now() - post_time > timedelta(hours=hours):
            continue
        
        title_lower = post.title.lower()
        if any(kw in title_lower for kw in keywords):
            opportunities.append({{
                'title': post.title,
                'url': f'https://reddit.com{{post.permalink}}',
                'subreddit': subreddit_name,
                'score': post.score,
                'comments': post.num_comments
            }})
    
    return opportunities

def main():
    reddit = get_reddit_client()
    all_opportunities = []
    
    for subreddit in SUBREDDITS:
        ops = monitor_subreddit(reddit, subreddit, KEYWORDS)
        all_opportunities.extend(ops)
    
    # Sort by engagement
    all_opportunities.sort(key=lambda x: x['score'] + x['comments'], reverse=True)
    
    print(f"Found {{len(all_opportunities)}} opportunities:")
    for op in all_opportunities[:10]:
        print(f"\\n• {{op['title'][:80]}}...")
        print(f"  👍 {{op['score']}} | 💬 {{op['comments']}}")
        print(f"  {{op['url']}}")

if __name__ == '__main__':
    main()
''',
            "filename": "reddit_monitor_official.py",
            "description": "Official Reddit API - Most reliable",
            "pros": ["Most reliable", "Full post data", "Proper API"],
            "cons": ["Requires Reddit app setup", "Rate limited (60/min)"],
            "setup_steps": [
                "1. Create app at https://www.reddit.com/prefs/apps",
                "2. Set environment variables:",
                "   export REDDIT_CLIENT_ID='your_id'",
                "   export REDDIT_CLIENT_SECRET='your_secret'",
                "3. pip install praw",
                "4. Run: python3 reddit_monitor_official.py"
            ],
            "expected_results": "5-15 opportunities/day with full analytics"
        }
    
    def get_all_reddit_methods(self) -> dict:
        """Get all 3 Reddit monitoring methods for comparison"""
        return {
            "methods": {
                "rss": {
                    "name": "RSS Feed Monitor",
                    "difficulty": "Easiest",
                    "setup_time": "2 minutes",
                    "pros": ["No API key", "No rate limits", "Reliable"],
                    "cons": ["Only titles", "No engagement data"],
                    "best_for": "Quick start, simple monitoring"
                },
                "oldreddit": {
                    "name": "Old.Reddit Scraper",
                    "difficulty": "Medium",
                    "setup_time": "5 minutes",
                    "pros": ["See upvotes/scores", "More details", "No API key"],
                    "cons": ["Requires delays", "Can be blocked", "Needs BeautifulSoup"],
                    "best_for": "When you need engagement data"
                },
                "official": {
                    "name": "Official Reddit API",
                    "difficulty": "Hardest",
                    "setup_time": "15 minutes",
                    "pros": ["Most reliable", "Full data", "Official support"],
                    "cons": ["Requires app registration", "Rate limited", "Authentication needed"],
                    "best_for": "Production, long-term use"
                }
            },
            "recommendation": "Start with RSS (easiest), upgrade to Official API if needed"
        }
    
    def generate_email_finder(self) -> dict:
        """Generate email scraping script."""
        return {
            "script": '''#!/usr/bin/env python3
# email_finder.py - Generated by Bronn

import requests
import re

def find_emails_on_page(url):
    """Scrape emails from a webpage"""
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        r = requests.get(url, headers=headers, timeout=30)
        
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}'
        emails = set(re.findall(pattern, r.text))
        
        filtered = {e for e in emails if not any(x in e.lower() 
                    for x in ['example', 'test', 'noreply'])}
        
        return filtered
    except:
        return set()

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        domain = sys.argv[1]
        emails = find_emails_on_page(domain)
        print(f"Found {len(emails)} emails:")
        for email in emails:
            print(f"  {email}")
    else:
        print("Usage: python3 email_finder.py https://example.com")
''',
            "filename": "email_finder.py",
            "description": "Finds emails on web pages",
            "usage": "python3 email_finder.py https://example.com",
            "expected_results": "3-10 emails per domain"
        }
    
    def get_outreach_template(self, platform: str = "linkedin") -> dict:
        """Get proven outreach templates."""
        templates = {
            "linkedin": {
                "template": """Hi {first_name},

Saw your post about {topic}. Quick question—have you tried {solution}?

We built something that {specific_benefit}. Not sure if it's relevant to your situation.

Either way, keep crushing it.
{your_name}""",
                "tips": [
                    "Reference specific post they made",
                    "Ask question, don't pitch immediately",
                    "Keep under 100 words",
                    "End without CTA (builds trust first)"
                ],
                "conversion_rate": "5-10%"
            },
            "email": {
                "template": """Subject: Quick question about {topic}

Hi {first_name},

Noticed you're working on {topic} at {company}.

We recently helped {similar_company} achieve {result}.

Worth a brief conversation to see if it applies to you?

{your_name}
{title}""",
                "tips": [
                    "Subject line = curiosity, not pitch",
                    "Mention specific company context",
                    "Social proof with similar company",
                    "Soft ask for conversation"
                ],
                "conversion_rate": "1-3%"
            },
            "twitter": {
                "template": """@{handle} Great thread on {topic}.

One thing we learned the hard way: {insight}.

Might save you some headaches.""",
                "tips": [
                    "Reply to their thread with value",
                    "Don't mention your product first",
                    "Build relationship, then DM",
                    "Be genuinely helpful"
                ],
                "conversion_rate": "3-5%"
            }
        }
        
        return {
            "platform": platform,
            **templates.get(platform, templates["linkedin"]),
            "recommended_volume": "20 personalized messages/day"
        }
    
    def get_growth_tactics(self, effort_level: str = "all") -> dict:
        """Get tactics by effort level."""
        tactics = {
            "easy": [
                {"name": "Reddit Monitoring (RSS)", "time": "5 min setup", "roi": "High", "method": "rss"},
                {"name": "Twitter Engagement", "time": "30 min/day", "roi": "Medium"},
                {"name": "LinkedIn Comments", "time": "30 min/day", "roi": "High"},
                {"name": "Quora Answering", "time": "1 hour/day", "roi": "Medium"}
            ],
            "medium": [
                {"name": "Reddit Monitoring (Old.Reddit)", "time": "10 min setup", "roi": "High", "method": "oldreddit"},
                {"name": "Content Repurposing", "time": "3 hours/week", "roi": "High"},
                {"name": "Email Outreach", "time": "1 hour/day", "roi": "Medium"},
                {"name": "Partnership Outreach", "time": "2 hours/week", "roi": "High"}
            ],
            "aggressive": [
                {"name": "Reddit Monitoring (Official API)", "time": "20 min setup", "roi": "High", "method": "official"},
                {"name": "Comparison Pages", "time": "4 hours/setup", "roi": "High", "risk": "Low"},
                {"name": "Review Generation", "time": "1 hour/week", "roi": "High", "risk": "Medium"}
            ]
        }
        
        return tactics if effort_level == "all" else {effort_level: tactics.get(effort_level, [])}
    
    def get_automation_status(self) -> dict:
        """Check if automation tools are available."""
        return {
            "scraper_available": self.automation_available,
            "reddit_methods": ["rss", "oldreddit", "official"],
            "recommended_start": "rss",
            "setup_required": {
                "rss": ["pip install feedparser"],
                "oldreddit": ["pip install requests beautifulsoup4"],
                "official": ["Reddit app registration", "pip install praw"]
            }
        }


# Tool functions
def create_growth_plan(objective: str, target_audience: str = "", platforms: list = None):
    """Create growth hacking plan."""
    skill = BronnSkill()
    return skill.create_growth_plan(objective, target_audience, platforms)

def generate_reddit_monitor(method: str = "rss", keywords: list = None, subreddits: list = None, webhook_url: str = ""):
    """Generate Reddit monitoring script."""
    skill = BronnSkill()
    return skill.generate_reddit_monitor(method, keywords, subreddits, webhook_url)

def get_all_reddit_methods():
    """Get all Reddit monitoring methods."""
    skill = BronnSkill()
    return skill.get_all_reddit_methods()

def generate_email_finder():
    """Generate email finder script."""
    skill = BronnSkill()
    return skill.generate_email_finder()

def get_outreach_template(platform: str = "linkedin"):
    """Get outreach templates."""
    skill = BronnSkill()
    return skill.get_outreach_template(platform)

def get_growth_tactics(effort_level: str = "all"):
    """Get growth tactics."""
    skill = BronnSkill()
    return skill.get_growth_tactics(effort_level)

def get_automation_status():
    """Check automation status."""
    skill = BronnSkill()
    return skill.get_automation_status()


if __name__ == "__main__":
    skill = BronnSkill()
    print("🏹 Bronn - Reddit Monitoring Methods:")
    print(skill.get_all_reddit_methods())
