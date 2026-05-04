# sandor-clegane

**Critic for Marketing HQ**

Sandor Clegane (The Hound) provides brutally honest content reviews. With Phase 1, he now uses LLM for intelligent, specific critique.

## Phase 1 Implementation: LLM Critique ✅

**INTELLIGENT BRUTAL HONESTY** - AI-powered content critique!

## Usage

### AI-Powered Review (NEW!)

```yaml
# Full content critique with LLM
- use sandor-clegane review_content:
    content: "{{ tyrion_output.content }}"
    content_type: "twitter"
    use_llm: true
```

### Rule-Based Review (Fallback)

```yaml
# Fast rule-based check
- use sandor-clegane review_content:
    content: "My marketing copy..."
    use_llm: false
```

### Specific Checks

```yaml
# Check just the hook/opening
- use sandor-clegane check_hook:
    opening: "We're excited to announce our new product..."

# Check for buzzwords
- use sandor-clegane check_buzzwords:
    content: "Our innovative solution..."
```

## Setup

```bash
# Optional - for AI critique
export OPENROUTER_API_KEY="sk-or-v1-..."

# Works without API key (rule-based only)
```

## Tools

### review_content
Full content review with brutal honesty.

**Input:**
```json
{
  "content": "Full content to review...",
  "content_type": "twitter",
  "use_llm": true
}
```

**Output (LLM Mode):**
```json
{
  "approved": false,
  "comment": "VERDICT: REJECTED\n\nREASON: Weak hook...\n\nISSUES:\n• Opening is boring\n• No specific proof\n\nFIXES:\n• Start with a bold claim\n• Add customer quote\n\n— Sandor",
  "mode": "llm_critique",
  "llm_used": true
}
```

**Output (Rule Mode):**
```json
{
  "approved": false,
  "comment": "This needs work.\n\n• Buzzword bullshit: innovative\n• Weak opening. Lead with value...\n\nFix it or I'll feed it to the dogs. — Sandor",
  "mode": "rules",
  "llm_used": false
}
```

### check_hook
Analyze just the opening/hook.

**Input:**
```json
{
  "opening": "We're excited to announce..."
}
```

**Output:**
```json
{
  "opening": "We're excited to announce...",
  "is_weak": true,
  "rule_based_warning": "Weak opening detected",
  "ai_feedback": "2/10 - Boring corporate speak...",
  "suggestions": [
    "Start with a surprising fact",
    "Ask a provocative question"
  ]
}
```

### check_buzzwords
Detect marketing jargon.

**Input:**
```json
{
  "content": "Our innovative, groundbreaking solution..."
}
```

**Output:**
```json
{
  "buzzwords_found": [
    {"word": "innovative", "issue": "Overused, vague"},
    {"word": "groundbreaking", "issue": "Show, don't tell"}
  ],
  "count": 2,
  "verdict": "2 buzzwords detected"
}
```

## What Sandor Checks

### With LLM (Phase 1)
1. **Hook** - Does it stop the scroll?
2. **Clarity** - No jargon, clear message
3. **Credibility** - Claims backed with proof?
4. **CTA** - Clear next action?
5. **Tone** - Sounds human, not corporate?

### Rule-Based (Always Active)
- Buzzwords (innovative, disruptive, etc.)
- Empty claims ("best" without proof)
- Corporate speak ("we're excited")
- Weak openings ("This is...", "We are...")
- Passive voice
- Missing CTA

## Critique Style

| Aspect | Approach |
|--------|----------|
| **Tone** | Brutal but constructive |
| **Specificity** | Exact issues with examples |
| **Actionability** | Specific fixes suggested |
| **Approval** | "It's not shit. Approved." |
| **Rejection** | List of issues + fixes |

## Implementation Status

| Feature | Status |
|---------|--------|
| LLM Critique | ✅ LIVE |
| Hook Analysis | ✅ LIVE |
| Buzzword Detection | ✅ LIVE |
| Rule-Based Fallback | ✅ LIVE |
| Content Type Awareness | ✅ LIVE |
| Specific Fix Suggestions | ✅ LIVE |
| Learning from Past Reviews | ⏳ Phase 2 |

## Agent Personality

- **Role:** Critic, Quality Gatekeeper
- **Style:** Brutally honest, no filter, actually helpful
- **Quote:** "It's not shit. Approved." / "Fix it or burn it."

## Author

Marketing HQ Team
