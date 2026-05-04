# daenerys-targaryen

**Strategist for Marketing HQ**

Daenerys Targaryen creates campaign strategies and positioning. With Phase 1 implementation, she now uses OpenRouter for flexible LLM access (200+ models including free options).

## Phase 1 Implementation: OpenRouter Integration ✅

**FLEXIBLE LLM ACCESS** - Use any model from 200+ providers including FREE models!

## Usage

### AI-Powered Strategy (NEW!)

```yaml
# Generate strategy with LLM (requires OpenRouter API key)
- use daenerys-targaryen create_strategy:
    title: "Q2 Product Launch Campaign"
    description: "Launch AgentPlace.sh to indie developers and bootstrapped founders"
    use_llm: true
```

**Output:** Complete 10-section strategy with:
- Dynamic positioning statement
- SMART objectives
- Detailed audience personas
- Channel strategy with budget
- 3-phase content calendar
- Risk assessment
- Week-by-week timeline
- Budget recommendations

### Template Mode (Fallback)

```yaml
# Use templates when no API key
- use daenerys-targaryen create_strategy:
    title: "Campaign Name"
    description: "Campaign description"
    # No use_llm or use_llm: false
```

## Setup

### 1. Get OpenRouter API Key

1. Go to https://openrouter.ai/keys
2. Create an account (free tier available)
3. Generate an API key
4. (Optional) Claim free $5 credit

### 2. Configure Environment

```bash
# Required
export OPENROUTER_API_KEY="sk-or-v1-..."

# Optional - choose your model (defaults to Claude 3.5 Sonnet)
export OPENROUTER_MODEL="anthropic/claude-3.5-sonnet"
```

### 3. Choose Your Model

```bash
# Recommended (default)
export OPENROUTER_MODEL="anthropic/claude-3.5-sonnet"

# Most capable (more expensive)
export OPENROUTER_MODEL="anthropic/claude-3-opus"

# OpenAI alternatives
export OPENROUTER_MODEL="openai/gpt-4o"
export OPENROUTER_MODEL="openai/gpt-4-turbo"

# Open source / Free options
export OPENROUTER_MODEL="meta-llama/llama-3.1-405b"
export OPENROUTER_MODEL="huggingfaceh4/zephyr-7b-beta:free"
export OPENROUTER_MODEL="meta-llama/llama-3.1-8b-instruct:free"
```

## Tools

### create_strategy
Create comprehensive campaign strategy.

**Input:**
```json
{
  "title": "Q2 Product Launch Campaign",
  "description": "Launch AgentPlace.sh to developers",
  "use_llm": true,
  "budget_hint": 50000,
  "timeline_weeks": 12
}
```

**Output (LLM Mode):**
```json
{
  "strategy": "# Campaign Strategy (AI-Generated via OpenRouter)...",
  "mode": "llm_generated",
  "model": "anthropic/claude-3.5-sonnet",
  "sections": 10,
  "confidence": "high"
}
```

**Output (Template Mode):**
```json
{
  "strategy": "# Campaign Strategy (TEMPLATE MODE)...",
  "mode": "template",
  "sections": 10,
  "confidence": "medium"
}
```

### analyze_positioning
Analyze competitive positioning.

**Input:**
```json
{
  "product": "AgentPlace.sh",
  "competitors": ["GitHub Marketplace", "Replicate"],
  "differentiator": "Buy once, own forever"
}
```

### plan_campaign
Full campaign planning with phases.

## Configuration

```json
{
  "skills": {
    "daenerys-targaryen": {
      "enabled": true,
      "llm": {
        "provider": "openrouter",
        "default_model": "anthropic/claude-3.5-sonnet",
        "fallback_to_template": true
      }
    }
  }
}
```

## Environment Variables

```bash
# Required for AI mode
export OPENROUTER_API_KEY="sk-or-v1-your-key"

# Optional - model selection
export OPENROUTER_MODEL="anthropic/claude-3.5-sonnet"

# Optional - for OpenRouter priority/boost
export OPENROUTER_HTTP_REFERER="https://yourdomain.com"
export OPENROUTER_X_TITLE="Your App Name"
```

## Popular Models on OpenRouter

| Model | Provider | Price | Best For |
|-------|----------|-------|----------|
| `anthropic/claude-3.5-sonnet` | Anthropic | $$ | Strategy, long-form (DEFAULT) |
| `anthropic/claude-3-opus` | Anthropic | $$$ | Most complex strategies |
| `openai/gpt-4o` | OpenAI | $$ | Fast, accurate |
| `openai/gpt-4-turbo` | OpenAI | $$ | Balanced |
| `meta-llama/llama-3.1-405b` | Meta | $ | Open source alternative |
| `google/gemini-1.5-pro` | Google | $$ | Multilingual |
| `mistralai/mistral-large` | Mistral | $ | EU provider |

### Free Models (Great for Testing!)

| Model | Limitations |
|-------|-------------|
| `huggingfaceh4/zephyr-7b-beta:free` | Lower quality, rate limited |
| `meta-llama/llama-3.1-8b-instruct:free` | Good for testing |
| `gryphe/mythomax-l2-13b:free` | Creative writing |

See all 200+ models at: https://openrouter.ai/models

## LLM vs Template Comparison

| Feature | LLM Mode | Template Mode |
|---------|----------|---------------|
| Positioning | Dynamic, specific | [placeholders] |
| Objectives | SMART, calculated | Generic examples |
| Audience | Detailed personas | [role/pain/goals] |
| Channels | Data-driven mix | Generic list |
| Timeline | Week-by-week | Month phases |
| Budget | Calculated ROAS | $X placeholder |
| Risks | Specific threats | Generic table |

## Implementation Status

| Feature | Status | Mode |
|---------|--------|------|
| OpenRouter Integration | ✅ LIVE | Primary provider |
| 200+ Model Support | ✅ LIVE | Via OPENROUTER_MODEL |
| Free Model Support | ✅ LIVE | Use `:free` suffix |
| Claude 3.5 Sonnet | ✅ LIVE | Default model |
| GPT-4/GPT-4o | ✅ LIVE | Via OpenRouter |
| Template Fallback | ✅ LIVE | No API key |
| Varys Data Integration | ⏳ Phase 2 | Auto-fetch research |
| Sam Data Integration | ⏳ Phase 2 | Auto-fetch forecasts |

## Agent Personality

- **Role:** Strategist, Visionary, Campaign Planner
- **Style:** Bold, visionary, "Break the wheel" mentality
- **Quote:** "This strategy aligns with our vision. Dracarys the competition."

## Author

Marketing HQ Team
