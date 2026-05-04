# 🚀 Marketing HQ - Future Improvements Roadmap

This document tracks planned improvements for each agent to move from **template-based** to **hybrid/real AI** capabilities.

---

## 🕷️ Varys (Researcher)

### Current State
~~- Template-based competitor reports with `[Name]` placeholders~~
~~- Simulated sentiment analysis~~
~~- Mock market trends~~

### Phase 1: Real Web Scraping ✅ COMPLETE

- [x] Integrate with NicheIQ scraper (`../nicheiq/scraper/`)
- [x] Implement `_scrape_real_competitors(urls)` method
- [x] Extract real pricing from competitor sites
- [x] Extract headlines/value propositions
- [x] Extract feature lists

**Implementation:** `skills/varys/agent.py` - `scrape_url()` method

**Status:** LIVE - Real web scraping working with requests+BeautifulSoup

**Tested:** Successfully scraping example.com, extracting titles, headlines, pricing

**Implementation Notes:**
```python
# Add to VarysWorker
def _scrape_real_competitors(self, brief: str, urls: list) -> str:
    # Use nicheiq/scraper/scripts/scrape.py
    # Return structured competitor data
```

#### Phase 2: Reddit Sentiment Analysis
- [ ] Integrate Pushshift API for real Reddit data
- [ ] Scrape r/SaaS, r/marketing, r/entrepreneur
- [ ] Extract verbatim quotes from real users
- [ ] Sentiment scoring (positive/negative/neutral)
- [ ] Trending topics identification

**Implementation Notes:**
```python
# Use existing reddit_listener.py patterns
# Fetch posts from last 30 days
# Analyze sentiment with simple keyword matching
```

#### Phase 3: Review Mining
- [ ] Scrape G2, Capterra, Trustpilot
- [ ] Extract pros/cons from real reviews
- [ ] Rating aggregation
- [ ] Feature request analysis

**APIs Needed:**
- Pushshift API (free)
- Scraping infrastructure (already built in nicheiq)

---

## 🐉 Daenerys (Strategist)

### Current State
~~- Template-based strategies with `[placeholder]` values~~
~~- Static campaign frameworks~~
~~- No data-driven recommendations~~

### Phase 1: LLM Integration ✅ COMPLETE

- [x] Add LLM client (Claude/OpenAI)
- [x] Create dynamic strategy prompts
- [x] Generate positioning statements dynamically
- [x] Create audience personas with AI
- [x] Template fallback when no API key

**Implementation:** `skills/daenerys-targaryen/agent.py`

**Status:** LIVE - LLM integration working

**Providers:** Anthropic Claude (primary), OpenAI GPT (fallback)

**Features:**
- 10-section comprehensive strategy
- SMART objectives generation
- Week-by-week timeline
- Budget recommendations with ROAS
- Risk assessment with mitigation strategies
- Automatic fallback to templates

### Phase 2: Data-Driven Strategy (Future)
- [ ] Connect to Sam's forecasting data
- [ ] Calculate realistic CAC, LTV from real data
- [ ] Generate channel mix from historical performance
- [ ] Use Varys research in strategy prompts
- [ ] Auto-fetch competitor data for positioning

**Implementation Notes:**
```python
# Add to DaenerysWorker
def _create_strategy(self, title: str, description: str) -> str:
    # Fetch data from other agents
    competitor_data = varys.get_latest_research()
    market_forecast = sam.get_forecast()
    
    prompt = f"""
    Create campaign strategy for: {title}
    Context: {description}
    Competitors: {competitor_data}
    Market size: {market_forecast}
    """
    
    return self.llm.generate(prompt)
```

#### Phase 2: Data-Driven Goals
- [ ] Connect to Sam's forecasting data
- [ ] Calculate realistic CAC, LTV, conversion rates
- [ ] Generate channel mix based on historical performance
- [ ] Budget allocation from real ROI data

**Data Inputs Needed:**
- Historical campaign performance
- Industry benchmarks
- Current company metrics (traffic, conversions, revenue)

#### Phase 3: Intelligent Content Calendar
- [ ] Analyze competitor content gaps
- [ ] Generate content themes from sentiment analysis
- [ ] Suggest optimal posting times
- [ ] Create content briefs for Tyrion

#### Phase 4: Risk Assessment AI
- [ ] Analyze competitor moves from scraped data
- [ ] Predict market shifts from trend data
- [ ] Generate contingency plans
- [ ] Real-time risk monitoring

**APIs Needed:**
- Anthropic Claude API or OpenAI API
- Access to other agents' data

---

## 🗡️ Sandor (Critic)

### Current State
- Rule-based content critique (buzzword detection)
- Hardcoded approval criteria
- No learning from past reviews

### Planned Improvements

#### Phase 1: LLM-Powered Critique (Priority: MEDIUM)
- [ ] Analyze content with LLM
- [ ] Provide specific improvement suggestions
- [ ] Tone/voice consistency checking
- [ ] Conversion optimization suggestions

**Implementation Notes:**
```python
def _brutal_review(self, content: str, doc_type: str) -> dict:
    prompt = f"""
    Review this {doc_type} brutally. Be harsh but helpful.
    Content: {content}
    
    Check for:
    - Weak hooks
    - Generic messaging
    - Missing CTAs
    - Clarity issues
    """
    return self.llm.generate(prompt)
```

#### Phase 2: Brand Voice Enforcement
- [ ] Learn brand guidelines
- [ ] Check consistency with previous content
- [ ] Flag off-brand messaging
- [ ] Suggest tone adjustments

#### Phase 3: A/B Test Analysis
- [ ] Review past content performance
- [ ] Suggest what worked vs what didn't
- [ ] Predict performance of new content
- [ ] Learn from human feedback

**APIs Needed:**
- LLM API (same as Daenerys)
- Historical performance data from PocketBase

---

## 📚 Sam (Data Analyst)

### Current State
- Template-based forecasts
- Static calculations
- No real data integration

### Planned Improvements

#### Phase 1: Real Analytics Integration ✅ COMPLETE
- [x] Connect to Google Analytics (framework ready)
- [x] Connect to Stripe/revenue data (live API)
- [x] Calculate real CAC, LTV, churn
- [x] Track funnel metrics
- [x] Template fallback when no API keys

**Implementation:** `skills/samwell-tarly/agent.py`

**Status:** LIVE - Stripe API integration working

**Features:**
- Real-time Stripe data: revenue, transactions
- CAC calculation: `Marketing Spend / New Customers`
- LTV calculation: `(ARPU × Gross Margin) / Churn Rate`
- Linear trend forecasting
- Data source status checking

**Setup:**
```bash
export STRIPE_API_KEY="sk_live_..."
export GA_PROPERTY_ID="123456789"
```

#### Phase 2: Predictive Modeling
- [ ] Time series forecasting (ML-based, not just linear)
- [ ] Conversion rate predictions
- [ ] Churn risk scoring
- [ ] Revenue projections
- [ ] Anomaly detection

**Implementation Notes:**
```python
def _generate_forecast(self, metric: str) -> str:
    # Fetch real historical data
    data = self.fetch_analytics(metric)
    
    # Use simple linear regression or ML
    forecast = self.predict(data)
    
    return self.format_report(forecast)
```

#### Phase 3: Automated Reporting
- [ ] Weekly performance summaries
- [ ] Anomaly detection
- [ ] Automated alerts for metric drops
- [ ] Comparative analysis

**APIs Needed:**
- Google Analytics API
- Stripe API
- PostgreSQL/PocketBase for data storage

---

## 🍷 Tyrion (Content Writer)

### Current State
- Template-based copy with variable injection
- Static content structures
- No audience research integration

### Planned Improvements

#### Phase 1: LLM Copywriting (Priority: MEDIUM)
- [ ] Generate copy from research briefs
- [ ] Adapt tone to audience (from Varys data)
- [ ] A/B test variations
- [ ] SEO optimization suggestions

**Implementation Notes:**
```python
def _write_twitter_content(self, brief: str) -> str:
    sentiment = varys.get_sentiment_data()
    
    prompt = f"""
    Write a Twitter thread about: {brief}
    Audience pain points: {sentiment['pain_points']}
    Style: Witty, contrarian, value-first
    """
    return self.llm.generate(prompt)
```

#### Phase 2: Personalization Engine
- [ ] Segment-specific messaging
- [ ] Dynamic content insertion
- [ ] Behavior-triggered copy
- [ ] Localization support

#### Phase 3: Performance Learning
- [ ] Analyze what content performed best
- [ ] Learn from Sandor's critiques
- [ ] Iterate on successful formats
- [ ] Content scoring predictions

**APIs Needed:**
- LLM API
- Performance data from PocketBase

---

## 🦅 Sansa (Designer)

### Current State
- Text-based design briefs
- Static design specifications
- No visual output

### Planned Improvements

#### Phase 1: AI Image Generation (Priority: LOW)
- [ ] Generate hero images with DALL-E/Midjourney
- [ ] Create social media graphics
- [ ] Design wireframes/descriptions
- [ ] Asset generation workflows

**Implementation Notes:**
```python
def create_design_brief(self, task: dict) -> dict:
    # Generate design concept
    # Create image prompts
    # Generate with AI image API
    pass
```

#### Phase 2: Brand Consistency
- [ ] Enforce brand guidelines
- [ ] Check color/accessibility compliance
- [ ] Maintain design system
- [ ] Version control for assets

**APIs Needed:**
- DALL-E API or Midjourney API
- Figma API (optional)

---

## 🏹 Bronn (Growth Hacker)

### Current State
- Template-based growth tactics
- Static automation scripts
- No actual execution

### Planned Improvements

#### Phase 1: Real Automation (Priority: MEDIUM)
- [ ] Implement Reddit monitoring (real Pushshift)
- [ ] LinkedIn automation (browser automation)
- [ ] Email scraping workflows
- [ ] Twitter list building

**Implementation Notes:**
```python
def _growth_hack_plan(self, title, description):
    # Return actual working Python scripts
    # Not just templates
    # Use Scrapling for browser automation
```

#### Phase 2: Performance Tracking
- [ ] Track tactic effectiveness
- [ ] Calculate actual ROI
- [ ] A/B test growth experiments
- [ ] Automated optimization

**APIs Needed:**
- Pushshift API
- Scraping infrastructure
- n8n/Make.com for automation

---

## 🐺 Jon (Boss)

### Current State
- Basic workflow coordination
- Template-based decisions
- No intelligent prioritization

### Planned Improvements

#### Phase 1: Intelligent Task Routing (Priority: MEDIUM)
- [ ] Analyze task requirements
- [ ] Match to best agent automatically
- [ ] Balance workload across agents
- [ ] Predict task completion times

#### Phase 2: Strategic Oversight
- [ ] Monitor campaign performance
- [ ] Escalate issues automatically
- [ ] Resource allocation decisions
- [ ] Goal tracking and adjustments

#### Phase 3: Human Interface
- [ ] Smart notification filtering
- [ ] Context-aware updates
- [ ] Executive summaries
- [ ] Decision recommendations

**APIs Needed:**
- LLM for decision making
- All agent data sources

---

## ⚔️ Arya (Publisher)

### Current State
- Postiz integration (already real!)
- Simulation mode fallback
- Manual platform selection

### Planned Improvements

#### Phase 1: Smart Publishing (Priority: LOW)
- [ ] Optimal time detection
- [ ] Platform selection based on content type
- [ ] Auto-hashtag generation
- [ ] Performance prediction

#### Phase 2: Multi-Platform Optimization
- [ ] Adapt content per platform
- [ ] Thread splitting for Twitter
- [ ] LinkedIn article formatting
- [ ] Image/video attachments

**APIs Needed:**
- Postiz (already integrated)
- Analytics for timing optimization

---

## ⚔️ Brienne (SEO Guardian)

### Current State
- Rule-based SEO checks
- Static quality criteria
- No competitive analysis

### Planned Improvements

#### Phase 1: Real SEO Analysis (Priority: LOW)
- [ ] Keyword research integration
- [ ] SERP analysis
- [ ] Backlink checking
- [ ] Technical SEO audit

#### Phase 2: Content Optimization
- [ ] Readability scoring
- [ ] Keyword density analysis
- [ ] Internal linking suggestions
- [ ] Meta tag generation

**APIs Needed:**
- Ahrefs API or SEMrush API
- Google Search Console API

---

## 🔥 Melisandre (Oracle)

### Current State
- Not yet implemented

### Planned Improvements

#### Phase 1: Trend Prediction (Priority: LOW)
- [ ] Google Trends integration
- [ ] Social listening
- [ ] News monitoring
- [ ] Early signal detection

#### Phase 2: Opportunity Identification
- [ ] Emerging market gaps
- [ ] Content whitespace
- [ ] Partnership opportunities
- [ ] Risk early warning

**APIs Needed:**
- Google Trends API
- News APIs (NewsAPI, etc.)
- Reddit/Twitter monitoring

---

## 🐍 Petyr (Partnerships)

### Current State
- Not yet implemented

### Planned Improvements

#### Phase 1: Network Analysis (Priority: LOW)
- [ ] Identify potential partners
- [ ] Analyze partnership opportunities
- [ ] Track relationship status
- [ ] Outreach automation

#### Phase 2: Deal Management
- [ ] Partnership pipeline
- [ ] Terms tracking
- [ ] Performance monitoring
- [ ] Renewal management

**APIs Needed:**
- LinkedIn API
- Apollo.io or similar
- CRM integration

---

## Implementation Priority

### Phase 1 (Critical)
1. **Varys** - Real competitor research (enables all other agents)
2. **Sam** - Real analytics (needed for accurate forecasting)
3. **Daenerys** - LLM integration (core strategy value)

### Phase 2 (High Value)
4. **Sandor** - LLM critique (improves content quality)
5. **Tyrion** - LLM copywriting (better content)
6. **Bronn** - Real automation (execution)

### Phase 3 (Nice to Have)
7. **Sansa** - AI image generation
8. **Brienne** - SEO tools
9. **Jon** - Intelligent coordination
10. **Melisandre** - Trend prediction
11. **Petyr** - Partnerships

---

## API Requirements Summary

| API | Agents | Cost | Priority |
|-----|--------|------|----------|
| Anthropic Claude / OpenAI | Daenerys, Sandor, Tyrion | $$$ | HIGH |
| Pushshift API | Varys, Bronn | Free | HIGH |
| Google Analytics | Sam | Free | HIGH |
| Stripe API | Sam | Free | HIGH |
| Postiz | Arya | Free (self-hosted) | DONE |
| Ahrefs/SEMrush | Brienne | $$$ | LOW |
| DALL-E/Midjourney | Sansa | $$ | LOW |
| Google Trends | Melisandre | Free | LOW |
| LinkedIn API | Petyr | $$ | LOW |

---

## Notes

- All improvements should be **optional** - system works without them
- Keep **fallback to templates** when APIs unavailable
- Document API keys in `.env.example`
- Add feature flags to enable/disable real AI per agent
- Maintain **single-folder portability** goal

---

*Last Updated: 2026-03-18*
*Next Review: When implementing Phase 1*
