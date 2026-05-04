#!/usr/bin/env python3
"""
Marketing HQ - Scraper Setup
Installs Scrapling and dependencies into scraper/venv/

Usage:
    python3 scraper/setup.py
"""

import subprocess
import sys
import os
from pathlib import Path

SCRAPER_DIR = Path(__file__).parent
VENV_DIR = SCRAPER_DIR / "venv"

def run(cmd, **kwargs):
    """Run a command and print output"""
    print(f"$ {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, **kwargs)
    if result.stdout:
        print(result.stdout)
    if result.stderr and result.returncode != 0:
        print(result.stderr, file=sys.stderr)
    return result.returncode == 0

def main():
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  🔍 Marketing HQ - Scraper Setup                         ║")
    print("║  Installing Scrapling into isolated environment          ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    
    # Check Python version
    version = sys.version_info
    if version < (3, 8):
        print("❌ Python 3.8+ required")
        return 1
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    print()
    
    # Create virtual environment
    if not VENV_DIR.exists():
        print("📦 Creating virtual environment...")
        if not run([sys.executable, "-m", "venv", str(VENV_DIR)]):
            print("❌ Failed to create virtual environment")
            return 1
        print("✅ Virtual environment created")
    else:
        print("⚠️  Virtual environment already exists")
    print()
    
    # Determine python/pip paths
    if os.name == "nt":  # Windows
        python_bin = VENV_DIR / "Scripts" / "python.exe"
        pip_bin = VENV_DIR / "Scripts" / "pip.exe"
    else:  # Unix/Linux/Mac
        python_bin = VENV_DIR / "bin" / "python3"
        pip_bin = VENV_DIR / "bin" / "pip3"
    
    # Upgrade pip
    print("📥 Upgrading pip...")
    run([str(pip_bin), "install", "--upgrade", "pip", "--quiet"])
    print()
    
    # Install Scrapling with all extras
    print("📥 Installing Scrapling (this may take a few minutes)...")
    print("   Downloading browsers and dependencies...")
    
    # Install scrapling with all features
    if not run([str(pip_bin), "install", "scrapling[all]", "--quiet"]):
        print("⚠️  Retry without [all] extras...")
        if not run([str(pip_bin), "install", "scrapling", "--quiet"]):
            print("❌ Failed to install Scrapling")
            return 1
    print("✅ Scrapling installed")
    print()
    
    # Install additional packages
    print("📥 Installing additional packages...")
    packages = ["feedparser", "requests", "beautifulsoup4", "lxml"]
    for pkg in packages:
        run([str(pip_bin), "install", pkg, "--quiet"])
    print("✅ Additional packages installed")
    print()
    
    # Test installation
    print("🧪 Testing installation...")
    test_script = """
import sys
sys.path.insert(0, '.')
from scraper.scraper import is_ready, version
if is_ready():
    print(f"✅ Scrapling {version()} ready!")
else:
    print("❌ Scrapling not available")
    sys.exit(1)
"""
    
    result = subprocess.run(
        [str(python_bin), "-c", test_script],
        cwd=SCRAPER_DIR.parent,
        capture_output=True,
        text=True
    )
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
        return 1
    
    print()
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  ✅ Scraper Setup Complete!                              ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print()
    print("The scraper is now ready to use.")
    print("Marketing HQ agents can now perform web scraping tasks.")
    print()
    print("Test it:")
    print("  python3 -c \"from scraper.scraper import fetch_basic; print(fetch_basic('https://example.com')[:100])\"")
    print()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
