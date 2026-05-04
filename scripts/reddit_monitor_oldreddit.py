#!/usr/bin/env python3
"""
Reddit Monitor - Old.Reddit Scraper
Scrapes old.reddit.com (simpler HTML, no JS)
⚠️  Use responsibly - add delays, respect rate limits
"""

import requests
import time
from bs4 import BeautifulSoup
import re
from datetime import datetime

# Configuration
KEYWORDS = ['ai agents', 'automation', 'productivity']
SUBREDDITS = ['SaaS', 'Entrepreneur', 'productivity']
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

def fetch_old_reddit(subreddit, pages=2):
    """Fetch posts from old.reddit.com"""
    posts = []
    after = None
    
    for page in range(pages):
        # Build URL
        url = f'https://old.reddit.com/r/{subreddit}/new/'
        if after:
            url += f'?count=25&after={after}'
        
        headers = {
            'User-Agent': USER_AGENT,
            'Accept': 'text/html'
        }
        
        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find all post entries
            entries = soup.find_all('div', class_='thing')
            
            for entry in entries:
                # Extract title
                title_elem = entry.find('a', class_='title')
                if not title_elem:
                    continue
                
                title = title_elem.get_text(strip=True)
                
                # Extract link
                href = title_elem.get('href', '')
                if href.startswith('/'):
                    full_url = f'https://old.reddit.com{href}'
                else:
                    full_url = href
                
                # Extract score
                score_elem = entry.find('div', class_='score likes')
                score = score_elem.get_text(strip=True) if score_elem else '0'
                
                # Extract time
                time_elem = entry.find('time')
                post_time = time_elem.get('datetime') if time_elem else ''
                
                posts.append({
                    'title': title,
                    'url': full_url,
                    'score': score,
                    'time': post_time,
                    'subreddit': subreddit
                })
            
            # Find "next page" link for pagination
            next_btn = soup.find('span', class_='next-button')
            if next_btn and next_btn.find('a'):
                # Extract 'after' parameter from next link
                next_link = next_btn.find('a')['href']
                match = re.search(r'after=([^&]+)', next_link)
                after = match.group(1) if match else None
            else:
                break
            
            # ⚠️  BE NICE - Wait between requests
            if page < pages - 1:
                print(f"  Page {page + 1} done. Waiting 2 seconds...")
                time.sleep(2)
                
        except Exception as e:
            print(f"Error on page {page}: {e}")
            break
    
    return posts

def filter_by_keywords(posts, keywords):
    """Filter posts containing keywords"""
    opportunities = []
    
    for post in posts:
        title_lower = post['title'].lower()
        matched = [kw for kw in keywords if kw in title_lower]
        
        if matched:
            post['matched_keywords'] = matched
            opportunities.append(post)
    
    return opportunities

def main():
    print("🔍 Scraping old.reddit.com...")
    print("⚠️  Adding delays to be respectful\n")
    
    all_posts = []
    
    for subreddit in SUBREDDITS:
        print(f"r/{subreddit}:")
        posts = fetch_old_reddit(subreddit, pages=2)
        all_posts.extend(posts)
        print(f"  Found {len(posts)} total posts")
        
        # Wait between subreddits
        time.sleep(3)
    
    # Filter by keywords
    opportunities = filter_by_keywords(all_posts, KEYWORDS)
    
    # Sort by score (extract number)
    def get_score(post):
        score_str = post['score'].replace('k', '000').replace('.', '')
        try:
            return int(score_str)
        except:
            return 0
    
    opportunities.sort(key=get_score, reverse=True)
    
    print(f"\n🎯 Found {len(opportunities)} opportunities:\n")
    
    for op in opportunities[:15]:
        print(f"• {op['title'][:80]}...")
        print(f"  Keywords: {', '.join(op['matched_keywords'])}")
        print(f"  👍 {op['score']} | r/{op['subreddit']}")
        print(f"  {op['url']}")
        print()

if __name__ == '__main__':
    main()
