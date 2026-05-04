#!/usr/bin/env python3
"""
Reddit Monitor - RSS Feed Version
No API key needed, just RSS feeds
"""

import feedparser
import re
from datetime import datetime

# Configuration
KEYWORDS = ['ai agents', 'automation', 'productivity']
SUBREDDITS = ['SaaS', 'Entrepreneur', 'productivity']

def fetch_rss(subreddit):
    """Fetch RSS feed from subreddit"""
    url = f'https://www.reddit.com/r/{subreddit}/new/.rss'
    
    try:
        feed = feedparser.parse(url)
        return feed.entries
    except Exception as e:
        print(f"Error fetching r/{subreddit}: {e}")
        return []

def check_keywords(title, keywords):
    """Check if title contains any keyword"""
    title_lower = title.lower()
    return [kw for kw in keywords if kw in title_lower]

def main():
    all_opportunities = []
    
    for subreddit in SUBREDDITS:
        print(f"Checking r/{subreddit}...")
        entries = fetch_rss(subreddit)
        
        for entry in entries[:50]:  # Last 50 posts
            title = entry.title
            matched_keywords = check_keywords(title, KEYWORDS)
            
            if matched_keywords:
                # Extract link
                link = entry.link
                # Clean Reddit tracking
                clean_link = re.sub(r'\?utm_source=.*$', '', link)
                
                all_opportunities.append({
                    'title': title,
                    'url': clean_link,
                    'subreddit': subreddit,
                    'keywords': matched_keywords,
                    'published': entry.get('published', 'Unknown')
                })
    
    print(f"\n🎯 Found {len(all_opportunities)} opportunities:\n")
    
    for op in all_opportunities[:10]:
        print(f"• {op['title'][:80]}...")
        print(f"  Matched: {', '.join(op['keywords'])}")
        print(f"  {op['url']}")
        print(f"  r/{op['subreddit']}")
        print()

if __name__ == '__main__':
    main()
