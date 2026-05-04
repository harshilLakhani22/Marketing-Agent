"""
Marketing HQ - Bundled Scraper Module
Self-contained web scraping with anti-bot bypass and adaptive selectors.
No external dependencies - everything installs into marketing-hq/scraper/venv/

Usage:
    from scraper.scraper import fetch_basic, fetch_stealth, fetch_dynamic
    from scraper.scraper import fetch_serp, fetch_rss, analyze_search_intent
"""

import sys
import os
from pathlib import Path

# ── Resolve bundled venv ────────────────────────────────────────────────────
SCRAPER_DIR = Path(__file__).parent
VENV_PYTHON = SCRAPER_DIR / "venv" / "bin" / "python3"
VENV_SITE_PACKAGES = None

# Find site-packages in the bundled venv
if (SCRAPER_DIR / "venv" / "lib").exists():
    for candidate in (SCRAPER_DIR / "venv" / "lib").glob("python*/site-packages"):
        VENV_SITE_PACKAGES = str(candidate)
        break

# Also check for Windows-style venv
if not VENV_SITE_PACKAGES and (SCRAPER_DIR / "venv" / "Lib" / "site-packages").exists():
    VENV_SITE_PACKAGES = str(SCRAPER_DIR / "venv" / "Lib" / "site-packages")

if VENV_SITE_PACKAGES and VENV_SITE_PACKAGES not in sys.path:
    sys.path.insert(0, VENV_SITE_PACKAGES)

# ── Import Scrapling from bundled venv ──────────────────────────────────────
try:
    from scrapling.fetchers import Fetcher, StealthyFetcher, DynamicFetcher
    _SCRAPLING_AVAILABLE = True
except ImportError:
    _SCRAPLING_AVAILABLE = False

# ── Public API ───────────────────────────────────────────────────────────────

def _check_available():
    if not _SCRAPLING_AVAILABLE:
        raise RuntimeError(
            "Scrapling not installed. Run: python3 scraper/setup.py\n"
            "   Or: ./setup.sh (which includes scraper setup)"
        )


def fetch_basic(url: str, selector: str = None, timeout: int = 30) -> dict:
    """
    Fast HTTP scrape — no JavaScript, no anti-bot.
    Use for: static pages, RSS feeds, simple HTML.

    Returns:
        {
            "url": str,
            "status": int,
            "text": str,           # full page text
            "html": str,           # full page HTML
            "elements": list[str], # matched selector text (if selector given)
            "success": bool,
            "error": str | None
        }
    """
    _check_available()
    try:
        page = Fetcher.get(url, timeout=timeout)
        result = {
            "url": url,
            "status": page.status,
            "text": page.get_all_text(strip=True),
            "html": str(page.html_content),
            "elements": [],
            "success": True,
            "error": None,
        }
        if selector:
            elements = page.css(selector)
            result["elements"] = [e.get_all_text(strip=True) for e in elements if e]
        return result
    except Exception as e:
        return {"url": url, "status": None, "text": "", "html": "", "elements": [], "success": False, "error": str(e)}


def fetch_stealth(url: str, selector: str = None, timeout: int = 60) -> dict:
    """
    Stealth fetch with anti-bot bypass (Cloudflare, fingerprinting).
    Use for: protected pages, sites with bot detection.

    Returns: same structure as fetch_basic
    """
    _check_available()
    try:
        page = StealthyFetcher.fetch(url, headless=True, network_idle=True)
        result = {
            "url": url,
            "status": page.status,
            "text": page.get_all_text(strip=True),
            "html": str(page.html_content),
            "elements": [],
            "success": True,
            "error": None,
        }
        if selector:
            elements = page.css(selector)
            result["elements"] = [e.get_all_text(strip=True) for e in elements if e]
        return result
    except Exception as e:
        return {"url": url, "status": None, "text": "", "html": "", "elements": [], "success": False, "error": str(e)}


def fetch_dynamic(url: str, selector: str = None, wait_for: str = None, timeout: int = 60) -> dict:
    """
    Full browser fetch for JavaScript-rendered pages (React, Vue, SPAs).
    Use for: dynamic content, pages requiring JS execution.

    Returns: same structure as fetch_basic
    """
    _check_available()
    try:
        kwargs = {"headless": True, "network_idle": True}
        if wait_for:
            kwargs["wait_selector"] = wait_for
        page = DynamicFetcher.fetch(url, **kwargs)
        result = {
            "url": url,
            "status": page.status,
            "text": page.get_all_text(strip=True),
            "html": str(page.html_content),
            "elements": [],
            "success": True,
            "error": None,
        }
        if selector:
            elements = page.css(selector)
            result["elements"] = [e.get_all_text(strip=True) for e in elements if e]
        return result
    except Exception as e:
        return {"url": url, "status": None, "text": "", "html": "", "elements": [], "success": False, "error": str(e)}


def fetch_auto(url: str, selector: str = None, prefer_stealth: bool = False) -> dict:
    """
    Smart fetch — tries basic first, falls back to stealth/dynamic on failure.
    Use for: unknown pages where you don't know what's needed.
    """
    _check_available()

    # Try basic first (fastest)
    if not prefer_stealth:
        result = fetch_basic(url, selector)
        if result["success"] and len(result["text"]) > 200:
            result["mode"] = "basic"
            return result

    # Fall back to stealth
    result = fetch_stealth(url, selector)
    if result["success"] and len(result["text"]) > 200:
        result["mode"] = "stealth"
        return result

    # Last resort: full dynamic browser
    result = fetch_dynamic(url, selector)
    result["mode"] = "dynamic"
    return result


def fetch_rss(url: str) -> list[dict]:
    """
    Fetch and parse an RSS/Atom feed. Returns list of items.

    Returns:
        [{"title": str, "link": str, "summary": str, "published": str}, ...]
    """
    _check_available()
    try:
        import feedparser
        feed = feedparser.parse(url)
        items = []
        for entry in feed.entries[:50]:
            title = getattr(entry, "title", "").strip()
            link = getattr(entry, "link", "").strip()
            summary = getattr(entry, "summary", "")[:300].strip()
            published = getattr(entry, "published", "").strip()
            if title:
                items.append({
                    "title": title,
                    "link": link,
                    "summary": summary,
                    "published": published,
                })
        return items
    except Exception:
        return []


def is_ready() -> bool:
    """Check if Scrapling is installed and ready."""
    return _SCRAPLING_AVAILABLE


def version() -> str:
    """Return Scrapling version string."""
    if not _SCRAPLING_AVAILABLE:
        return "not installed"
    try:
        import scrapling
        return scrapling.__version__
    except Exception:
        return "unknown"


# ── SERP Scraping (SEO & Research Features) ─────────────────────────────────

def fetch_serp(query: str, num_results: int = 10, geo: str = "us") -> dict:
    """
    Scrape Google SERP for a keyword query.
    No API key needed — uses browser automation.

    Returns:
        {
            "query": str,
            "results": [
                {
                    "position": int,
                    "title": str,
                    "url": str,
                    "snippet": str,
                    "domain": str,
                }
            ],
            "people_also_ask": [str],
            "related_searches": [str],
            "total_results": str,
            "success": bool,
            "error": str | None,
        }
    """
    _check_available()
    try:
        # Build Google search URL
        query_enc = query.replace(" ", "+")
        url = f"https://www.google.com/search?q={query_enc}&num={num_results}&hl=en&gl={geo}"

        # Use stealth mode to avoid bot detection
        page = StealthyFetcher.fetch(url, headless=True, network_idle=True)

        results = []
        people_also_ask = []
        related_searches = []

        # Extract organic results - try multiple selectors for different Google layouts
        result_containers = page.css("div.yuRUbf")  # Modern Google layout
        if not result_containers:
            result_containers = page.css("div.g")   # Classic layout
        if not result_containers:
            result_containers = page.css("div[data-async-context] div.g")
        if not result_containers:
            result_containers = page.css("div#search div[data-hveid]")

        for idx, container in enumerate(result_containers[:num_results], 1):
            try:
                # Get the link element
                link_els = container.css("a[href]")
                if not link_els or len(link_els) == 0:
                    continue
                
                link_el = link_els[0]
                href = link_el.attrib.get("href", "")
                if not href or href.startswith("/"):
                    continue
                
                # Clean URL
                if href.startswith("/url?q="):
                    href = href.split("/url?q=")[1].split("&")[0]

                # Title
                title = ""
                title_els = container.css("h3")
                if title_els and len(title_els) > 0:
                    title = title_els[0].get_all_text(strip=True)
                
                if not title:
                    title = link_el.get_all_text(strip=True)

                # Snippet
                snippet = ""
                snippet_selectors = ["div.VwiC3b", "span.aCOpRe", "div.s3v94d", 
                                    "div[data-sncf]", "div.yXK7lf", "div.MUxGbd",
                                    "div.lEBKkf"]
                for sel in snippet_selectors:
                    snippet_els = container.css(sel)
                    if snippet_els and len(snippet_els) > 0:
                        snippet = snippet_els[0].get_all_text(strip=True)
                        if snippet:
                            break

                # Domain
                domain = ""
                if href:
                    from urllib.parse import urlparse
                    try:
                        domain = urlparse(href).netloc.replace("www.", "")
                    except:
                        pass

                if title and href and domain:
                    results.append({
                        "position": idx,
                        "title": title,
                        "url": href,
                        "snippet": snippet,
                        "domain": domain,
                    })
            except Exception as e:
                continue

        # Extract People Also Ask
        paa_containers = page.css('div[jsname="yEVEwb"] div[data-q]')
        for paa in paa_containers[:8]:
            question = paa.attrib.get("data-q", "")
            if question:
                people_also_ask.append(question)

        # Extract Related Searches
        related = page.css("div#brs a, div.brs_col a")
        for rel in related[:10]:
            text = rel.get_text(strip=True)
            if text:
                related_searches.append(text)

        # Extract result count
        result_stats = page.css("div#result-stats")
        total_results = result_stats.get_text(strip=True) if result_stats else ""

        return {
            "query": query,
            "results": results,
            "people_also_ask": people_also_ask,
            "related_searches": related_searches,
            "total_results": total_results,
            "success": len(results) > 0,
            "error": None,
        }

    except Exception as e:
        return {
            "query": query,
            "results": [],
            "people_also_ask": [],
            "related_searches": [],
            "total_results": "",
            "success": False,
            "error": str(e),
        }


def fetch_keyword_suggestions(seed: str) -> list[str]:
    """
    Get Google Autocomplete suggestions for a seed keyword.
    Returns list of suggested queries.
    """
    _check_available()
    try:
        seed_enc = seed.replace(" ", "+")
        url = f"https://www.google.com/complete/search?q={seed_enc}&client=firefox"

        result = fetch_basic(url)
        if not result["success"]:
            return []

        # Parse JSON response
        import json
        try:
            data = json.loads(result["text"])
            if len(data) > 1 and isinstance(data[1], list):
                return data[1]
        except:
            pass

        return []
    except Exception:
        return []


def analyze_search_intent(query: str) -> dict:
    """
    Analyze search intent for a keyword based on SERP features.
    Returns: Informational, Navigational, Transactional, Commercial Investigation
    """
    serp = fetch_serp(query, num_results=5)

    if not serp["success"]:
        return {"intent": "unknown", "confidence": 0, "signals": []}

    signals = []
    scores = {
        "informational": 0,
        "navigational": 0,
        "transactional": 0,
        "commercial": 0,
    }

    # Check for shopping results
    if any("shop" in r["url"] or "amazon" in r["url"] or "ebay" in r["url"]
           for r in serp["results"]):
        scores["transactional"] += 3
        signals.append("Shopping/ecommerce sites in top results")

    # Check for review sites
    review_sites = ["review", "best", "top", "compare", "vs", "comparison"]
    if any(any(rs in r["url"] or rs in r["title"].lower()
               for rs in review_sites) for r in serp["results"]):
        scores["commercial"] += 3
        signals.append("Review/comparison sites present")

    # Check for brand terms in query
    brand_terms = ["official", "login", "signin", "app", "download"]
    if any(bt in query.lower() for bt in brand_terms):
        scores["navigational"] += 3
        signals.append("Brand/navigational terms in query")

    # Check for question words
    question_words = ["how", "what", "why", "when", "where", "who", "is", "are", "can", "does"]
    if any(qw in query.lower() for qw in question_words):
        scores["informational"] += 2
        signals.append("Question format detected")

    # Check for transactional words
    transactional = ["buy", "purchase", "order", "price", "cost", "cheap", "deal", "sale", "discount"]
    if any(t in query.lower() for t in transactional):
        scores["transactional"] += 3
        signals.append("Transactional terms detected")

    # Determine dominant intent
    dominant = max(scores, key=scores.get)
    confidence = min(100, scores[dominant] * 20)

    intent_labels = {
        "informational": "Informational (learn/know)",
        "navigational": "Navigational (go to site)",
        "transactional": "Transactional (buy/purchase)",
        "commercial": "Commercial Investigation (compare/best)",
    }

    return {
        "intent": intent_labels.get(dominant, dominant),
        "short_intent": dominant,
        "confidence": confidence,
        "signals": signals,
        "scores": scores,
    }


# ── Reddit Scraping (for Varys - Research Agent) ────────────────────────────

def fetch_reddit(subreddit: str, sort: str = "hot", limit: int = 25) -> list[dict]:
    """
    Fetch posts from a subreddit (uses old.reddit for reliability).
    
    Args:
        subreddit: Name without r/ (e.g., "marketing")
        sort: hot, new, top, rising
        limit: Number of posts (max ~100)
    
    Returns:
        [{"title": str, "url": str, "score": int, "comments": int, 
          "author": str, "permalink": str}, ...]
    """
    _check_available()
    try:
        url = f"https://old.reddit.com/r/{subreddit}/{sort}/?limit={limit}"
        result = fetch_stealth(url, selector=".thing")
        
        if not result["success"]:
            return []
        
        posts = []
        for element in result.get("elements", []):
            try:
                # Parse HTML from element
                from scrapling import TextHandler
                handler = TextHandler(element)
                
                title_el = handler.css_first("a.title")
                if not title_el:
                    continue
                    
                title = title_el.get_text(strip=True)
                post_url = title_el.attrib.get("href", "")
                
                # Make permalink absolute
                if post_url.startswith("/"):
                    post_url = f"https://old.reddit.com{post_url}"
                
                # Get score
                score_el = handler.css_first(".score.unvoted, .score.likes")
                score = score_el.get_text(strip=True) if score_el else "0"
                try:
                    score = int(score.replace(",", ""))
                except:
                    score = 0
                
                # Get comment count
                comments_el = handler.css_first("a.comments")
                comments = 0
                if comments_el:
                    comment_text = comments_el.get_text(strip=True)
                    try:
                        comments = int(comment_text.split()[0].replace(",", ""))
                    except:
                        pass
                
                # Get author
                author_el = handler.css_first("a.author")
                author = author_el.get_text(strip=True) if author_el else "[deleted]"
                
                # Get permalink
                permalink_el = handler.css_first("a.comments")
                permalink = ""
                if permalink_el:
                    permalink = permalink_el.attrib.get("href", "")
                    if permalink.startswith("/"):
                        permalink = f"https://old.reddit.com{permalink}"
                
                posts.append({
                    "title": title,
                    "url": post_url,
                    "score": score,
                    "comments": comments,
                    "author": author,
                    "permalink": permalink,
                })
            except Exception:
                continue
        
        return posts
    except Exception as e:
        return []


def search_reddit(query: str, limit: int = 25) -> list[dict]:
    """
    Search Reddit for posts matching a query.
    
    Args:
        query: Search query
        limit: Number of results
    
    Returns:
        Same format as fetch_reddit
    """
    _check_available()
    try:
        query_enc = query.replace(" ", "+")
        url = f"https://old.reddit.com/search?q={query_enc}&limit={limit}"
        result = fetch_stealth(url, selector=".search-result-link")
        
        if not result["success"]:
            return []
        
        posts = []
        for element in result.get("elements", []):
            try:
                from scrapling import TextHandler
                handler = TextHandler(element)
                
                title_el = handler.css_first("a.search-title")
                if not title_el:
                    continue
                
                title = title_el.get_text(strip=True)
                post_url = title_el.attrib.get("href", "")
                
                # Get subreddit
                subreddit_el = handler.css_first("a.search-subreddit")
                subreddit = subreddit_el.get_text(strip=True) if subreddit_el else ""
                
                posts.append({
                    "title": title,
                    "url": post_url,
                    "score": 0,  # Search results don't show score
                    "comments": 0,
                    "author": "",
                    "permalink": post_url,
                    "subreddit": subreddit,
                })
            except Exception:
                continue
        
        return posts
    except Exception as e:
        return []


# ── Competitor Analysis ─────────────────────────────────────────────────────

def analyze_competitor(url: str) -> dict:
    """
    Basic competitor website analysis.
    
    Returns:
        {
            "url": str,
            "title": str,
            "description": str,
            "headings": list[str],
            "links": list[str],
            "social_links": list[str],
            "success": bool,
            "error": str | None,
        }
    """
    _check_available()
    try:
        result = fetch_auto(url)
        
        if not result["success"]:
            return {"url": url, "success": False, "error": result.get("error", "Failed to fetch")}
        
        from scrapling import TextHandler
        html = result.get("html", "")
        handler = TextHandler(html)
        
        # Extract title
        title_el = handler.css_first("title")
        title = title_el.get_text(strip=True) if title_el else ""
        
        # Extract meta description
        desc_el = handler.css_first('meta[name="description"]')
        description = desc_el.attrib.get("content", "") if desc_el else ""
        
        # Extract headings
        headings = []
        for h in handler.css("h1, h2"):
            text = h.get_text(strip=True)
            if text and len(text) < 200:
                headings.append(text)
        
        # Extract all links
        links = []
        social_links = []
        social_domains = ["twitter.com", "x.com", "facebook.com", "linkedin.com", 
                         "instagram.com", "youtube.com", "github.com", "t.co"]
        
        for link in handler.css("a[href]"):
            href = link.attrib.get("href", "")
            if href.startswith("http"):
                links.append(href)
                if any(sd in href for sd in social_domains):
                    social_links.append(href)
        
        return {
            "url": url,
            "title": title,
            "description": description,
            "headings": headings[:10],
            "links": list(set(links))[:20],
            "social_links": list(set(social_links)),
            "success": True,
            "error": None,
        }
    except Exception as e:
        return {"url": url, "success": False, "error": str(e)}
