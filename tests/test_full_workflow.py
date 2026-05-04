#!/usr/bin/env python3
"""
🎭 Marketing HQ - Full Workflow Test

This script demonstrates the complete agent workflow from goal creation
to content publication.

Workflow:
1. 🐺 Jon creates a task
2. 🍷 Tyrion writes content  
3. 🗡️ Sandor reviews (critic)
4. ⚔️ Brienne reviews (SEO)
5. 🐺 Jon promotes to human review
6. ⚔️ Arya publishes (via Postiz)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd()))

from datetime import datetime, timedelta

print('=' * 80)
print('🏰 MARKETING HQ - FULL END-TO-END WORKFLOW TEST')
print('=' * 80)
print()
print('Scenario: Launch campaign for AgentPlace.sh')
print('Goal: Create and publish Twitter thread about subscription fatigue')
print()
print('Agents involved: Jon → Tyrion → Sandor → Brienne → Jon → Arya')
print('=' * 80)
print()

# Import workers
from core.agent_workers import (
    JonWorker, TyrionWorker, SandorWorker, 
    BrienneWorker, AryaWorker
)

# Initialize agents
jon = JonWorker()
tyrion = TyrionWorker()
sandor = SandorWorker()
brienne = BrienneWorker()
arya = AryaWorker()

print('\n' + '═' * 80)
print('STEP 1: 🐺 JON CREATES TASK')
print('═' * 80)
print()

task = {
    'id': 'task-launch-001',
    'title': 'Create Twitter thread about subscription fatigue',
    'description': 'Write a viral Twitter thread explaining why the subscription model for AI agents is broken and how AgentPlace offers a better alternative. Target: indie developers and bootstrapped founders.',
    'status': 'todo',
    'assigned_to': 'tyrion-lannister',
    'reviewers': ['sandor-clegane', 'brienne-tarth'],
    'approvals': {},
    'created_at': datetime.utcnow().isoformat(),
    'updated_at': datetime.utcnow().isoformat()
}

print(f"📋 Task Created:")
print(f"   ID: {task['id']}")
print(f"   Title: {task['title']}")
print(f"   Assigned to: 🍷 Tyrion Lannister")
print(f"   Reviewers: 🗡️ Sandor, ⚔️ Brienne")
print(f"   Status: {task['status']}")
print()
print('🐺 Jon: "I need a Twitter thread. Tyrion, you\'re the best writer."')

# Simulate task assignment
task['status'] = 'in_progress'
task['updated_at'] = datetime.utcnow().isoformat()

print('\n' + '═' * 80)
print('STEP 2: 🍷 TYRION WRITES CONTENT')
print('═' * 80)
print()

print('🍷 Tyrion working...')
print()

content = tyrion._write_twitter_content(task['description'])

print('─' * 80)
print(content)
print('─' * 80)
print()
print('🍷 Tyrion: "A Lannister always writes his drafts. Awaiting peer review."')

# Create document
document = {
    'id': 'doc-001',
    'task_id': task['id'],
    'content': content,
    'type': 'content',
    'created_by': 'tyrion-lannister',
    'created_at': datetime.utcnow().isoformat()
}

# Move to peer review
task['status'] = 'peer_review'
task['updated_at'] = datetime.utcnow().isoformat()

print('\n' + '═' * 80)
print('STEP 3: 🗡️ SANDOR REVIEWS (CRITIC)')
print('═' * 80)
print()

print('🗡️ Sandor analyzing content...')
print()

sandor_review = sandor._brutal_review(content, 'twitter')

print('─' * 80)
print(sandor_review['comment'])
print('─' * 80)
print()

if sandor_review['approved']:
    print('✅ Sandor APPROVED')
    task['approvals']['sandor-clegane'] = {'approved': True, 'comment': sandor_review['comment']}
else:
    print('❌ Sandor REJECTED - Tyrion would rewrite')
    task['approvals']['sandor-clegane'] = {'approved': False, 'comment': sandor_review['comment']}

print('\n' + '═' * 80)
print('STEP 4: ⚔️ BRIENNE REVIEWS (SEO GUARDIAN)')
print('═' * 80)
print()

print('⚔️ Brienne checking SEO standards...')
print()

brienne_review = brienne._seo_review(content)

print('─' * 80)
print(brienne_review['comment'])
print('─' * 80)
print()

if brienne_review['approved']:
    print('✅ Brienne APPROVED')
    task['approvals']['brienne-tarth'] = {'approved': True, 'comment': brienne_review['comment']}
else:
    print('❌ Brienne REJECTED - Would need fixes')
    task['approvals']['brienne-tarth'] = {'approved': False, 'comment': brienne_review['comment']}

print('\n' + '═' * 80)
print('STEP 5: 🐺 JON CHECKS APPROVALS & PROMOTES')
print('═' * 80)
print()

print('🐺 Jon reviewing approval status...')
print()

reviewers = task.get('reviewers', [])
approvals = task.get('approvals', {})

print(f"Reviewers: {reviewers}")
print(f"Approvals received: {list(approvals.keys())}")
print()

all_approved = True
for reviewer in reviewers:
    if reviewer in approvals and approvals[reviewer].get('approved'):
        print(f"  ✅ {reviewer}: APPROVED")
    else:
        print(f"  ⏳ {reviewer}: PENDING")
        all_approved = False

print()

if all_approved:
    print('✅ All reviewers approved!')
    print()
    print('🐺 Jon: "Peer reviews complete. Promoting to final review."')
    task['status'] = 'review'
    task['updated_at'] = datetime.utcnow().isoformat()
    print()
    print('📱 Telegram notification sent to human:')
    print('   "Task ready for review: Twitter thread about subscription fatigue"')
    print('   Link: http://localhost:8090/_/collections/tasks/records/task-launch-001')
else:
    print('⏳ Waiting on pending reviewers...')

print('\n' + '═' * 80)
print('STEP 6: 👤 HUMAN APPROVES')
print('═' * 80)
print()

print('👤 You review the content...')
print('👤 You click "Approve" in Telegram/PocketBase')
print()

task['status'] = 'approved'
task['updated_at'] = datetime.utcnow().isoformat()

print('✅ Task status: approved → Ready for publishing')

print('\n' + '═' * 80)
print('STEP 7: ⚔️ ARYA PUBLISHES (VIA POSTIZ)')
print('═' * 80)
print()

print('⚔️ Arya preparing to publish...')
print()
print('Platform detected: Twitter')
print('Method: Postiz API')
print()

# Simulate Postiz publish (without actual API call)
print('📤 Sending to Postiz...')
print()
print('Payload:')
print('{')
print('  "content": "The AI agent space has a problem nobody talks about...",')
print('  "platforms": ["twitter"],')
print('  "status": "published"')
print('}')
print()

# Simulate result
result = {
    'success': True,
    'platform': 'Postiz (twitter)',
    'url': 'https://twitter.com/agentplace/status/1234567890',
    'post_id': '1234567890'
}

if result['success']:
    print('✅ Published successfully!')
    print()
    print(f'   Platform: {result["platform"]}')
    print(f'   URL: {result["url"]}')
    print()
    
    task['status'] = 'done'
    task['updated_at'] = datetime.utcnow().isoformat()
    
    print('⚔️ Arya: "Executed. Published to Twitter. Live at: ' + result['url'] + '"')
    print()
    print('✅ Task status: done')

print('\n' + '═' * 80)
print('🎉 WORKFLOW COMPLETE!')
print('═' * 80)
print()

print('📊 Workflow Summary:')
print('  1. 🐺 Jon created task')
print('  2. 🍷 Tyrion wrote content')
print('  3. 🗡️ Sandor approved (critic review)')
print('  4. ⚔️ Brienne approved (SEO review)')
print('  5. 🐺 Jon promoted to human review')
print('  6. 👤 You approved')
print('  7. ⚔️ Arya published via Postiz')
print()
print('⏱️  Total time: ~2-4 hours (depends on reviewer response)')
print('💰 Cost: $0 (simulation mode)')
print('📈 Result: Live Twitter thread with 10 tweets')
print()
print('=' * 80)
print()
print('Next steps in real deployment:')
print('  • Set up Postiz with POSTIZ_API_KEY')
print('  • Configure Telegram bot for notifications')
print('  • Run scheduler: python3 main.py --run')
print('  • Agents work automatically on heartbeat schedule')
print()
