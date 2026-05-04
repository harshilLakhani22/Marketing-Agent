#!/usr/bin/env python3
"""
Marketing HQ - Scraper Test Script
Verify that the scraper is properly installed and working.
"""

import sys
import os
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent))

def test_import():
    """Test that scraper module can be imported"""
    print("🔍 Testing scraper import...")
    try:
        from scraper.scraper import is_ready, version
        print(f"   ✅ Scraper module imported")
        print(f"   📦 Scrapling version: {version()}")
        return is_ready()
    except ImportError as e:
        print(f"   ❌ Failed to import: {e}")
        return False

def test_basic_fetch():
    """Test basic HTTP fetch"""
    print("\n🔍 Testing basic fetch...")
    try:
        from scraper.scraper import fetch_basic
        result = fetch_basic("https://httpbin.org/html", selector="h1")
        
if result["success"]:
            print(f"   ✅ Basic fetch working")
            print(f"   📄 Status: {result['status']}")
            print(f"   📝 Title: {result['text'][:50]}...")
            return True
        else:
            print(f"   ❌ Fetch failed: {result.get('error')}")
            return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_serp():
    """Test SERP scraping"""
    print("\n🔍 Testing SERP scraping...")
    try:
        from scraper.scraper import fetch_serp
        result = fetch_serp("open source marketing tools", num_results=5)
        
        if result["success"] and len(result["results"]) > 0:
            print(f"   ✅ SERP scraping working")
            print(f"   🔍 Query: {result['query']}")
            print(f"   📊 Results: {len(result['results'])} found")
            print(f"   💡 People Also Ask: {len(result['people_also_ask'])} questions")
            return True
        else:
            print(f"   ⚠️  SERP returned no results (may be rate limited)")
            return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_reddit():
    """Test Reddit scraping"""
    print("\n🔍 Testing Reddit scraping...")
    try:
        from scraper.scraper import fetch_reddit
        result = fetch_reddit("marketing", sort="hot", limit=5)
        
        if len(result) > 0:
            print(f"   ✅ Reddit scraping working")
            print(f"   📊 Posts fetched: {len(result)}")
            print(f"   📝 Top post: {result[0]['title'][:60]}...")
            return True
        else:
            print(f"   ⚠️  Reddit returned no results")
            return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def main():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  🔍 Marketing HQ - Scraper Test                          ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    results = {
        "import": test_import(),
        "basic_fetch": test_basic_fetch(),
        "serp": test_serp(),
        "reddit": test_reddit(),
    }
    
    print("\n" + "="*58)
    print("📊 TEST RESULTS")
    print("="*58)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"   {status} - {test_name.replace('_', ' ').title()}")
    
    passed_count = sum(results.values())
    total_count = len(results)
    
    print("\n" + "="*58)
    print(f"Total: {passed_count}/{total_count} tests passed")
    print("="*58)
    
    if passed_count == total_count:
        print("\n🎉 All tests passed! Scraper is ready to use.")
        return 0
    elif passed_count >= 2:
        print("\n⚠️  Some tests failed, but scraper is partially functional.")
        print("   Agents can still perform basic scraping tasks.")
        return 0
    else:
        print("\n❌ Scraper not fully functional.")
        print("   Run: python3 scraper/setup.py")
        return 1

if __name__ == "__main__":
    sys.exit(main())
