#!/bin/bash
# Marketing HQ Campaign Starter
# Usage: ./start-campaign.sh --name "Campaign Name" --product "Description"

set -e

# Parse arguments
CAMPAIGN_NAME=""
PRODUCT_DESC=""
BUDGET=""
TIMELINE="30"

while [[ $# -gt 0 ]]; do
  case $1 in
    --name)
      CAMPAIGN_NAME="$2"
      shift 2
      ;;
    --product)
      PRODUCT_DESC="$2"
      shift 2
      ;;
    --budget)
      BUDGET="$2"
      shift 2
      ;;
    --timeline)
      TIMELINE="$2"
      shift 2
      ;;
    *)
      echo "Unknown option: $1"
      exit 1
      ;;
  esac
done

if [ -z "$CAMPAIGN_NAME" ] || [ -z "$PRODUCT_DESC" ]; then
  echo "Usage: $0 --name 'Campaign Name' --product 'Product description' [--budget 500] [--timeline 30]"
  exit 1
fi

echo "🏰 Marketing HQ - Starting Campaign"
echo "===================================="
echo "Name: $CAMPAIGN_NAME"
echo "Product: $PRODUCT_DESC"
echo "Budget: ${BUDGET:-'Not specified'}"
echo "Timeline: ${TIMELINE} days"
echo ""

# Check if running in OpenClaw workspace
if [ -d "/root/.openclaw/workspace/marketing-hq" ]; then
  MARKETING_HQ_DIR="/root/.openclaw/workspace/marketing-hq"
elif [ -d "$HOME/marketing-hq" ]; then
  MARKETING_HQ_DIR="$HOME/marketing-hq"
else
  echo "❌ Marketing HQ not found. Please clone it first:"
  echo "   git clone https://github.com/jaimil-creator/marketing-hq.git"
  exit 1
fi

cd "$MARKETING_HQ_DIR"

# Check virtual environment
if [ ! -d "venv" ]; then
  echo "🔧 Setting up environment..."
  ./setup.sh
fi

source venv/bin/activate

# Start PocketBase if not running
if ! curl -s http://127.0.0.1:8090/api/health > /dev/null 2>&1; then
  echo "🔄 Starting PocketBase..."
  ./pocketbase serve &
  sleep 3
fi

# Create campaign via Python
echo "🎯 Creating campaign..."
python3 << EOF
import sys
sys.path.insert(0, '$MARKETING_HQ_DIR')

from core.jon_task_creator import TaskCreator
import os

os.chdir('$MARKETING_HQ_DIR')

# Initialize task creator
jon = TaskCreator()

# Create campaign brief
campaign_goal = f"Launch marketing campaign for: $PRODUCT_DESC"
context = {
    "campaign_name": "$CAMPAIGN_NAME",
    "product_description": "$PRODUCT_DESC",
    "budget": "${BUDGET:-'TBD'}",
    "timeline_days": $TIMELINE,
    "target_platforms": ["twitter", "linkedin", "indiehackers"],
    "target_audience": "to_be_researched"
}

print(f"🐺 Jon Snow: Creating campaign '$CAMPAIGN_NAME'")
task_id = jon.create_campaign_brief(campaign_goal, context)
print(f"✅ Campaign created with ID: {task_id}")
print(f"")
print(f"📋 Next steps:")
print(f"   1. Varys will research the market")
print(f"   2. Daenerys will create strategy")
print(f"   3. You'll receive approval requests via Telegram")
print(f"")
print(f"Run 'marketing-hq status' to check progress")
EOF

echo ""
echo "✨ Campaign '$CAMPAIGN_NAME' started!"
