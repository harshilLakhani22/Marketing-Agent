# brienne-tarth

**SEO Guardian for Marketing HQ**

Brienne of Tarth ensures content meets SEO standards. With Phase 1, she now provides intelligent SEO analysis with LLM-enhanced optimization suggestions.

## Phase 1 Implementation: Intelligent SEO Analysis ✅

**COMPREHENSIVE SEO REVIEWS** - Technical + content quality + LLM-enhanced insights!

## Usage

### Full SEO Review (NEW!)

```yaml
# Comprehensive SEO analysis with LLM
- use brienne-tarth check_seo:
    content: "{{ tyrion_output.content }}"
    content_type: "blog"
    use_llm: true
```

### Structure Analysis

```yaml
# Check headers, length, readability
- use brienne-tarth analyze_structure:
    content: "My blog post content..."
```

### Meta Tag Suggestions

```yaml
# Get title and meta description suggestions
- use brienne-tarth suggest_meta_tags:
    content: "My blog post content..."
    target_keyword: "ai agent marketplace"
```

### Keyword Analysis

```yaml
# Check keyword usage and density
- use brienne-tarth check_keyword_usage:
    content: "My content..."
    keyword: "email marketing"
```

## Setup

```bash
# Optional - for enhanced AI analysis
export OPENROUTER_API_KEY="sk-or-v1-..."

# Works without API key (rule-based only)
```

## Tools

### check_seo
Comprehensive SEO review.

**Input:**
```json
{
  "content": "Full content to review...",
  "content_type": "blog",
  "use_llm": true
}
```

**Output (LLM Enhanced):**
```json
{
  "approved": true,
  "comment": "SEO standards met...\n\n---\nSEO Optimization Suggestions:\n\nSEO_SCORE: 85\nIMPROVEMENTS:\n- Add H3 subsections\n- Include more internal links\nTITLE_SUGGESTION: Best AI Agents 2024: Complete Guide\nMETA_DESCRIPTION: Discover the best AI agents...\n\n---\nMy duty is fulfilled. — Brienne",
  "mode": "llm_enhanced",
  "llm_used": true,
  "seo_score": 85
}
```

**Output (Rules Only):**
```json
{
  "approved": false,
  "comment": "My duty requires me to reject this.\n\n• Missing H1\n• Too short (150 words)\n• No external links\n\nStandards must be upheld. — Brienne",
  "mode": "rules",
  "llm_used": false
}
```

### analyze_structure
Analyze content structure.

**Output:**
```json
{
  "headers": {"h1": 1, "h2": 4, "h3": 0, "structure_score": "good"},
  "length": {"word_count": 1200, "status": "good"},
  "readability": {"avg_sentence_length": 18.5, "status": "easy"},
  "links": {"external": 3, "internal": 2},
  "images": 2,
  "lists": 5
}
```

### suggest_meta_tags
Get title and meta suggestions.

**Output:**
```json
{
  "title_tag": {
    "suggestions": ["Best AI Agents 2024 | Complete Buyer's Guide"],
    "length": 45,
    "max_length": 60
  },
  "meta_description": {
    "suggestion": "Discover the best AI agents for 2024. Our comprehensive guide compares features, pricing, and use cases to help you choose.",
    "length": 148,
    "max_length": 155
  }
}
```

### check_keyword_usage
Analyze keyword usage.

**Output:**
```json
{
  "keyword": "email marketing",
  "count": 12,
  "word_count": 800,
  "density": "1.50%",
  "status": "optimal",
  "positions": {
    "first_100_words": true,
    "in_h1": false,
    "in_h2": true
  }
}
```

## SEO Checks Performed

### Technical SEO
- ✅ H1 tag (exactly one)
- ✅ H2/H3 structure
- ✅ External links (authority)
- ✅ Internal links
- ✅ Image alt text
- ✅ Title tag length
- ✅ Meta description

### Content Quality
- ✅ Word count (minimums)
- ✅ Readability (sentence length)
- ✅ Keyword density (1-2.5%)
- ✅ Scannability (lists)
- ✅ Active voice
- ✅ Keyword placement

### LLM-Enhanced (when configured)
- 🧠 SEO score (0-100)
- 🧠 Title tag suggestions
- 🧠 Meta description generation
- 🧠 Keyword recommendations
- 🧠 Content gap analysis
- 🧠 Search intent alignment

## SEO Standards

| Element | Requirement |
|---------|-------------|
| **H1** | Exactly 1 per page |
| **H2** | Minimum 2 |
| **Word Count** | 600+ for blogs |
| **Sentence Length** | Average < 20 words |
| **Keyword Density** | 1-2.5% |
| **External Links** | 2-3 per article |
| **Internal Links** | 2-5 per article |
| **Images** | 1 per 500 words |
| **Title Tag** | 60 characters max |
| **Meta Description** | 155 characters max |

## Implementation Status

| Feature | Status |
|---------|--------|
| Header Structure Check | ✅ LIVE |
| Content Length Check | ✅ LIVE |
| Readability Analysis | ✅ LIVE |
| Link Analysis | ✅ LIVE |
| Image Optimization | ✅ LIVE |
| Keyword Density Check | ✅ LIVE |
| LLM SEO Scoring | ✅ LIVE |
| Meta Tag Suggestions | ✅ LIVE |
| Content Structure Analysis | ✅ LIVE |
| Real-time SERP Analysis | ⏳ Phase 2 |

## Agent Personality

- **Role:** SEO Guardian, Quality Enforcer
- **Style:** Thorough, detail-oriented, unwavering
- **Quote:** "Standards must be upheld."

## Author

Marketing HQ Team
