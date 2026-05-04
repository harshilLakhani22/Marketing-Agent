# Marketing HQ Setup Guide

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/jaimil-creator/marketing-hq.git
cd marketing-hq
```

### 2. Run Setup Script

```bash
./setup.sh
```

This will:
- Check Python version (3.8+ required)
- Create virtual environment
- Install dependencies
- Download PocketBase
- Initialize database schema
- Create helper scripts

### 3. Configure Environment

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```bash
# Required
POCKETBASE_URL=http://127.0.0.1:8090

# Optional - for notifications
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here

# Optional - for social publishing
POSTIZ_URL=http://localhost:4200
POSTIZ_API_KEY=your_postiz_api_key

# Optional - for AI content generation
ANTHROPIC_API_KEY=your_anthropic_key
OPENAI_API_KEY=your_openai_key
```

### 4. Start PocketBase

```bash
./pocketbase serve
```

Access admin UI at: http://127.0.0.1:8090/_/
- Default login: `admin@marketing-hq.local` / `changeme123`

### 5. Start Marketing HQ

```bash
source venv/bin/activate
python3 main.py --run
```

## Postiz Integration (Optional)

For multi-platform social publishing:

```bash
# Install Postiz via Docker
docker run -d \
  --name postiz \
  -p 4200:4200 \
  -v postiz-data:/app/data \
  ghcr.io/gitroomhq/postiz-app:latest
```

Then connect your social accounts and get API key from Settings → API.

## Telegram Bot Setup (Optional)

For notifications and approvals:

1. Message @BotFather on Telegram
2. Create new bot with `/newbot`
3. Copy the bot token
4. Get your chat ID by messaging @userinfobot
5. Add both to `.env`

## Troubleshooting

### Port Already in Use

If port 8090 is taken:
```bash
./pocketbase serve --http="127.0.0.1:8091"
# Update POCKETBASE_URL in .env
```

### Permission Denied

```bash
chmod +x setup.sh start.sh pocketbase
```

### Missing Dependencies

```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Directory Structure After Setup

```
marketing-hq/
├── venv/                    # Virtual environment
├── pocketbase              # PocketBase binary
├── pb_data/                # PocketBase data
├── agents/                 # Agent SOUL files
├── core/                   # Engine files
├── scraper/                # Web scraper
└── generated-content/      # Output directory
```

## Daily Usage

### Quick Start
```bash
source venv/bin/activate
./start.sh
```

### Check Status
```bash
python3 main.py --status
```

### View Reports
```bash
python3 main.py --report
```

## Updating

```bash
git pull
source venv/bin/activate
pip install -r requirements.txt
```
