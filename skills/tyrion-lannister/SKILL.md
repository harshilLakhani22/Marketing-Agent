# tyrion-lannister

**Content Writer for Marketing HQ**

Tyrion Lannister creates marketing copy that converts. With Phase 1, he now uses LLM (via OpenRouter) for dynamic, high-quality content generation.

## Phase 1 Implementation: LLM Copywriting ✅

**AI-POWERED CONTENT** - Witty, contrarian copy that converts!

## Usage

### AI-Powered Content (NEW!)

```yaml
# Write Twitter thread with LLM
- use tyrion-lannister write_twitter_thread:
    topic: "Why AI subscriptions are broken"
    angle: "contrarian"
    num_tweets: 10
    use_llm: true
```

```yaml
# Write blog post with LLM
- use tyrion-lannister write_blog_post:
    title: "The Subscription Trap"
    topic: "AI agent pricing models"
    tone: "witty"
    use_llm: true
```

### Template Mode (Fallback)

```yaml
# Use templates when no API key
- use tyrion-lannister write_twitter_thread:
    topic: "My topic"
    use_llm: false
```

## Setup

```bash
# Set OpenRouter API key
export OPENROUTER_API_KEY="sk-or-v1-..."

# Optional - choose model (default: Claude 3.5 Sonnet)
export OPENROUTER_MODEL="anthropic/claude-3.5-sonnet"
```

## Tools

### write_twitter_thread
Create a viral Twitter thread.

**Input:**
```json
{
  "topic": "Why subscriptions suck",
  "angle": "contrarian",
  "num_tweets": 10,
  "use_llm": true
}
```

**Output (LLM Mode):**
```json
{
  "content": "1/ The thing about subscriptions... 🧵\n\n2/ ...",
  "mode": "llm_generated",
  "model": "anthropic/claude-3.5-sonnet",
  "topic": "Why subscriptions suck",
  "angle": "contrarian"
}
```

### write_blog_post
Write a blog post.

**Input:**
```json
{
  "title": "The Subscription Trap",
  "topic": "AI pricing",
  "tone": "witty",
  "use_llm": true
}
```

### write_email
Compose a marketing email.

**Input:**
```json
{
  "purpose": "announcement",
  "audience": "early_adopters",
  "cta": "Check out our launch",
  "use_llm": true
}
```

### write_landing_page
Create landing page copy.

**Input:**
```json
{
  "product": "AgentPlace.sh",
  "key_benefit": "Buy once, own forever",
  "target_audience": "indie developers",
  "use_llm": true
}
```

### get_llm_status
Check LLM configuration.

## Configuration

```json
{
  "skills": {
    "tyrion-lannister": {
      "enabled": true,
      "llm": {
        "provider": "openrouter",
        "default_model": "anthropic/claude-3.5-sonnet"
      }
    }
  }
}
```

## Content Types

| Type | LLM Mode | Template Mode |
|------|----------|---------------|
| **Twitter Thread** | Dynamic hooks, viral structure | Generic template |
| **Blog Post** | 800-1200 words, storytelling | Outline with placeholders |
| **Email** | Personal, single CTA | Corporate template |
| **Landing Page** | High-converting sections | Basic structure |

## Model Recommendations

| Model | Best For |
|-------|----------|
| `anthropic/claude-3.5-sonnet` | All content (default) |
| `anthropic/claude-3-opus` | Long-form, creative |
| `openai/gpt-4o` | Fast, accurate |
| `meta-llama/llama-3.1-8b-instruct:free` | Testing (free) |

## Implementation Status

| Feature | Status |
|---------|--------|
| OpenRouter Integration | ✅ LIVE |
| Twitter Threads | ✅ LIVE |
| Blog Posts | ✅ LIVE |
| Emails | ✅ LIVE |
| Landing Pages | ✅ LIVE |
| Template Fallback | ✅ LIVE |
| Performance Learning | ⏳ Phase 2 |
| A/B Testing | ⏳ Phase 2 |

## Agent Personality

- **Role:** Content Writer, Copywriter
- **Style:** Witty, clever, contrarian, value-first
- **Quote:** "A Lannister always writes his drafts."

## Author

Marketing HQ Team
