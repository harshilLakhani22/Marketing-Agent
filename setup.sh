#!/bin/bash
# Marketing HQ - Complete Setup Script
# Creates virtual environment, installs dependencies, and sets up PocketBase

set -e  # Exit on error

echo "╔══════════════════════════════════════════════════════════╗"
echo "║  🏰 Marketing HQ - Complete Setup                        ║"
echo "║  Virtual Environment + Dependencies + Database          ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Step 1: Check Python version
echo "🔍 Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
REQUIRED_VERSION="3.8"

if [ "$(printf '%s\n' "$REQUIRED_VERSION" "$PYTHON_VERSION" | sort -V | head -n1)" != "$REQUIRED_VERSION" ]; then
    echo -e "${RED}❌ Python 3.8+ required. Found: $PYTHON_VERSION${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python $PYTHON_VERSION found${NC}"

# Step 2: Create virtual environment
echo ""
echo "📦 Setting up virtual environment..."

if [ -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Virtual environment already exists${NC}"
    read -p "Recreate it? (y/N): " recreate
    if [[ $recreate =~ ^[Yy]$ ]]; then
        rm -rf venv
        echo "🗑️  Removed old virtual environment"
    fi
fi

if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}✅ Virtual environment created (venv/)${NC}"
fi

# Step 3: Activate virtual environment and install dependencies
echo ""
echo "📥 Installing Python dependencies..."
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip --quiet

# Install requirements
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt --quiet
    echo -e "${GREEN}✅ Dependencies installed${NC}"
else
    echo -e "${YELLOW}⚠️  requirements.txt not found, installing core packages...${NC}"
    pip install requests schedule --quiet
    echo -e "${GREEN}✅ Core dependencies installed${NC}"
fi

# Step 4: Create activation helper scripts
echo ""
echo "📝 Creating helper scripts..."

# Create activate script for easy activation
cat > activate.sh << 'EOF'
#!/bin/bash
# Quick activation script for Marketing HQ

if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
    echo "✅ Virtual environment activated"
    echo ""
    echo "Available commands:"
    echo "  python3 main.py --setup     # First time setup"
    echo "  python3 main.py --run       # Run full system"
    echo "  python3 main.py --scheduler # Run scheduler only"
    echo "  python3 main.py --status    # Check status"
else
    echo "❌ Virtual environment not found. Run ./setup.sh first."
fi
EOF
chmod +x activate.sh

# Create Windows activation script
cat > activate.bat << 'EOF'
@echo off
REM Quick activation script for Marketing HQ (Windows)

if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    echo ✅ Virtual environment activated
    echo.
    echo Available commands:
    echo   python main.py --setup     # First time setup
    echo   python main.py --run       # Run full system
    echo   python main.py --scheduler # Run scheduler only
    echo   python main.py --status    # Check status
) else (
    echo ❌ Virtual environment not found. Run setup.bat first.
)
EOF

# Create Windows setup batch file
cat > setup.bat << 'EOF'
@echo off
REM Marketing HQ - Windows Setup Script

echo ========================================
echo   Marketing HQ - Windows Setup
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)

REM Create virtual environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
    echo ✅ Virtual environment created
) else (
    echo ⚠️  Virtual environment already exists
)

REM Activate and install
echo 📥 Installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
echo ✅ Dependencies installed

echo.
echo ========================================
echo   Setup complete!
echo ========================================
echo.
echo Next steps:
echo   1. Run: activate.bat
echo   2. Run: python main.py --setup
echo.
EOF

echo -e "${GREEN}✅ Helper scripts created${NC}"

# Step 5: Download PocketBase
echo ""
echo "📥 Downloading PocketBase..."

if [ ! -f "pocketbase" ]; then
    # Detect OS and architecture
    OS=$(uname -s)
    ARCH=$(uname -m)
    
    PB_VERSION="0.22.0"
    
    if [ "$OS" = "Linux" ]; then
        if [ "$ARCH" = "x86_64" ]; then
            PB_URL="https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_linux_amd64.zip"
        elif [ "$ARCH" = "aarch64" ]; then
            PB_URL="https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_linux_arm64.zip"
        else
            echo -e "${YELLOW}⚠️  Unknown architecture: $ARCH. Trying amd64...${NC}"
            PB_URL="https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_linux_amd64.zip"
        fi
    elif [ "$OS" = "Darwin" ]; then
        if [ "$ARCH" = "arm64" ]; then
            PB_URL="https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_darwin_arm64.zip"
        else
            PB_URL="https://github.com/pocketbase/pocketbase/releases/download/v${PB_VERSION}/pocketbase_${PB_VERSION}_darwin_amd64.zip"
        fi
    else
        echo -e "${RED}❌ Unsupported OS: $OS${NC}"
        exit 1
    fi
    
    echo "   Downloading from: $PB_URL"
    wget -q --show-progress "$PB_URL" -O pocketbase.zip
    unzip -q pocketbase.zip
    rm pocketbase.zip
    chmod +x pocketbase
    echo -e "${GREEN}✅ PocketBase downloaded${NC}"
else
    echo -e "${YELLOW}⚠️  PocketBase already exists${NC}"
fi

# Step 6: Create pb_data directory
mkdir -p pb_data
mkdir -p generated-content

# Step 7: Create .env template
echo ""
echo "📝 Creating environment template..."

if [ ! -f ".env" ]; then
cat > .env << 'EOF'
# Marketing HQ - Environment Configuration
# Copy this file and fill in your values

# PocketBase (local database)
POCKETBASE_URL=http://127.0.0.1:8090

# Telegram Bot (optional - for notifications)
# Get from @BotFather: https://t.me/botfather
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Postiz (optional - for multi-platform publishing)
# https://github.com/gitroomhq/postiz-app
POSTIZ_URL=http://localhost:4200
POSTIZ_API_KEY=your_postiz_api_key

# AI APIs (optional - for content generation)
ANTHROPIC_API_KEY=your_anthropic_key
OPENAI_API_KEY=your_openai_key
EOF
    echo -e "${GREEN}✅ .env template created${NC}"
else
    echo -e "${YELLOW}⚠️  .env already exists${NC}"
fi

# Step 8: Start PocketBase and initialize database
echo ""
echo "📊 Initializing database..."

# Start PocketBase in background
./pocketbase serve --http=127.0.0.1:8090 &
PB_PID=$!

# Wait for server to start
echo "   Waiting for PocketBase to start..."
sleep 4

# Run database initialization
venv/bin/python database/init_schema.py || python3 database/init_schema.py

# Stop PocketBase
kill $PB_PID 2>/dev/null || true
wait $PB_PID 2>/dev/null || true

echo -e "${GREEN}✅ Database initialized${NC}"

# Step 9: Setup Scraper (self-contained)
echo ""
echo "🔍 Setting up Scraper module..."
if [ -f "scraper/setup.py" ]; then
    echo "   Installing Scrapling into scraper/venv/..."
    python3 scraper/setup.py
    echo -e "${GREEN}✅ Scraper ready${NC}"
else
    echo -e "${YELLOW}⚠️  Scraper setup not found${NC}"
fi

# Step 10: Create quick-start script
cat > start.sh << 'EOF'
#!/bin/bash
# Marketing HQ - Quick Start Script

# Activate virtual environment
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# Load environment variables
if [ -f ".env" ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

echo "🏰 Starting Marketing HQ..."
echo ""

# Check if PocketBase is running
if ! curl -s http://127.0.0.1:8090/api/health > /dev/null 2>&1; then
    echo "🚀 Starting PocketBase..."
    ./pocketbase serve --http=127.0.0.1:8090 &
    sleep 3
fi

# Run Marketing HQ
python3 main.py --run
EOF
chmod +x start.sh

echo ""
echo "╔══════════════════════════════════════════════════════════╗"
echo "║  ✅ SETUP COMPLETE!                                      ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""
echo -e "${GREEN}Virtual Environment:${NC} venv/"
echo -e "${GREEN}Scraper Environment:${NC} scraper/venv/"
echo -e "${GREEN}Dependencies:${NC} Installed"
echo -e "${GREEN}Database:${NC} PocketBase ready"
echo -e "${GREEN}Scraper:${NC} Scrapling installed"
echo -e "${GREEN}Config:${NC} .env template created"
echo ""
echo "📋 NEXT STEPS:"
echo ""
echo "1. Activate environment:"
echo "   source venv/bin/activate"
echo "   # OR run: ./activate.sh"
echo ""
echo "2. Configure environment (optional):"
echo "   nano .env  # Add your API keys"
echo ""
echo "3. Start the system:"
echo "   python3 main.py --run"
echo "   # OR run: ./start.sh"
echo ""
echo "📖 COMMANDS:"
echo "   python3 main.py --setup    # Re-run setup"
echo "   python3 main.py --run      # Run everything"
echo "   python3 main.py --status   # Check status"
echo ""
echo "🔍 SCRAPER USAGE:"
echo "   Agents can now scrape websites, SERPs, Reddit, and more."
echo "   See scraper/README.md for details."
echo ""
