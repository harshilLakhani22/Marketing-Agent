"""
Marketing HQ - Main Entry Point
Integrates all components: scheduler, workers, notifications, human workflow
"""

import os
import sys
import argparse
from pathlib import Path

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent))

from core.scheduler import run_scheduler, AGENTS
from core.jon_task_creator import jon_create_tasks_from_goals
from core.human_workflow import check_human_reviews, register_all_commands
from notifications.telegram_bot import send_telegram_message

def print_banner():
    print("""
╔══════════════════════════════════════════════════════════╗
║  🏰 Marketing HQ - Multi-Agent Marketing System          ║
║  13 AI Agents Working Together                           ║
╚══════════════════════════════════════════════════════════╝
    """)

def cmd_setup(args):
    """Run initial setup"""
    print_banner()
    print("🔧 Running setup...\n")
    
    # Check if pocketbase exists
    if not Path("pocketbase").exists():
        print("📥 Downloading PocketBase...")
        import subprocess
        subprocess.run(["bash", "setup.sh"], check=False)
    else:
        print("✅ PocketBase already installed")
    
    print("\n📊 Initializing database...")
    import subprocess
    result = subprocess.run(["python3", "database/init_schema.py"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    
    print("\n✅ Setup complete!")
    print("\nNext steps:")
    print("  1. Start PocketBase: ./pocketbase serve")
    print("  2. Run scheduler: python3 main.py --scheduler")
    print("  3. Or run everything: python3 main.py --run")

def cmd_scheduler(args):
    """Run the heartbeat scheduler"""
    print_banner()
    
    # Register Telegram commands
    register_all_commands()
    
    # Send startup notification
    send_telegram_message("🏰 <b>Marketing HQ is online</b>\n\n13 agents reporting for duty.")
    
    # Run scheduler
    run_scheduler()

def cmd_jon(args):
    """Run Jon's task creation manually"""
    print_banner()
    count = jon_create_tasks_from_goals()
    print(f"\nCreated {count} new tasks")

def cmd_check_reviews(args):
    """Check for human reviews and notify"""
    count = check_human_reviews()
    print(f"Notified about {count} tasks ready for review")

def cmd_telegram_test(args):
    """Test Telegram connection"""
    print("📱 Testing Telegram...")
    
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    
    if not bot_token or not chat_id:
        print("❌ TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID must be set")
        print("\nTo set:")
        print("  export TELEGRAM_BOT_TOKEN='your_token'")
        print("  export TELEGRAM_CHAT_ID='your_chat_id'")
        return
    
    success = send_telegram_message("🏰 <b>Marketing HQ Test</b>\n\nIf you see this, notifications are working!")
    
    if success:
        print("✅ Telegram test successful")
    else:
        print("❌ Telegram test failed")

def cmd_status(args):
    """Show system status"""
    from core.human_workflow import cmd_status
    print(cmd_status([]))

def main():
    parser = argparse.ArgumentParser(
        description="Marketing HQ - Multi-Agent Marketing System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 main.py --setup         # Initial setup
  python3 main.py --scheduler     # Run agent scheduler
  python3 main.py --jon           # Manually run task creation
  python3 main.py --check-reviews # Check for reviews
  python3 main.py --status        # Show system status
  python3 main.py --telegram-test # Test Telegram
        """
    )
    
    parser.add_argument("--setup", action="store_true", help="Initial setup")
    parser.add_argument("--scheduler", action="store_true", help="Run heartbeat scheduler")
    parser.add_argument("--jon", action="store_true", help="Run Jon's task creation")
    parser.add_argument("--check-reviews", action="store_true", help="Check for human reviews")
    parser.add_argument("--status", action="store_true", help="Show system status")
    parser.add_argument("--telegram-test", action="store_true", help="Test Telegram")
    parser.add_argument("--run", action="store_true", help="Run full system (scheduler + task creation)")
    
    args = parser.parse_args()
    
    if args.setup:
        cmd_setup(args)
    elif args.scheduler:
        cmd_scheduler(args)
    elif args.jon:
        cmd_jon(args)
    elif args.check_reviews:
        cmd_check_reviews(args)
    elif args.status:
        cmd_status(args)
    elif args.telegram_test:
        cmd_telegram_test(args)
    elif args.run:
        print_banner()
        print("🚀 Starting full system...\n")
        
        # Register commands
        register_all_commands()
        
        # Send startup message
        send_telegram_message("🏰 <b>Marketing HQ is online</b>\n\nFull system starting...")
        
        # Create initial tasks
        print("📋 Creating initial tasks...")
        jon_create_tasks_from_goals()
        
        # Start scheduler
        print("\n⏰ Starting scheduler...")
        run_scheduler()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
