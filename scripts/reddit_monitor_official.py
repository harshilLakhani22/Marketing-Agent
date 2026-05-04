#!/usr/bin/env python3
"""
Reddit Monitor - Official API Version
More reliable than Pushshift, requires Reddit app
"""

import praw
import os
from datetime import datetime, timedelta

# Configuration
KEYWORDS = ['ai agents', 'automation', 'productivity']
SUBREDDITS = ['SaaS', 'Entrepreneur', 'productivity']
WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK', '')

def get_reddit_client():
    """Initialize Reddit API client"""
    return praw.Reddit(
        client_id=os.getenv('REDDIT_CLIENT_ID'),
        client_secret=os.getenv('REDDIT_CLIENT_SECRET'),
        user_agent='MarketingHQ Bot v1.0',
        username=os.getenv('REDDIT_USERNAME'),  # Optional
        password=os.getenv('REDDIT_PASSWORD')   # Optional
    )

def monitor_subreddit(reddit, subreddit_name, keywords, hours=24):
    """Monitor a subreddit for keyword mentions"""
    subreddit = reddit.subreddit(subreddit_name)
    opportunities = []
    
    # Get posts from last 24 hours
    for post in subreddit.new(limit=100):
        post_time = datetime.fromtimestamp(post.created_utc)
        if datetime.now() - post_time > timedelta(hours=hours):
            continue
        
        title_lower = post.title.lower()
        if any(kw in title_lower for kw in keywords):
            opportunities.append({
                'title': post.title,
                'url': f'https://reddit.com{post.permalink}',
                'subreddit': subreddit_name,
                'score': post.score,
                'comments': post.num_comments
            })
    
    return opportunities

def main():
    reddit = get_reddit_client()
    all_opportunities = []
    
    for subreddit in SUBREDDITS:
        print(f"Checking r/{subreddit}...")
        ops = monitor_subreddit(reddit, subreddit, KEYWORDS)
        all_opportunities.extend(ops)
    
    # Sort by engagement (score + comments)
    all_opportunities.sort(key=lambda x: x['score'] + x['comments'], reverse=True)
    
    print(f"\nFound {len(all_opportunities)} opportunities:")
    for op in all_opportunities[:10]:
        print(f"\n• {op['title'][:80]}...")
        print(f"  {op['url']}")
        print(f"  👍 {op['score']} | 💬 {op['comments']}")

if __name__ == '__main__':
    main()
