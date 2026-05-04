# samwell-tarly

**Data Analyst for Marketing HQ**

Samwell Tarly analyzes performance metrics, creates forecasts, and provides data-driven insights. With Phase 1, he now integrates with real analytics APIs (Google Analytics, Stripe).

## Phase 1 Implementation: Real Analytics Integration ✅

**LIVE DATA FROM REAL SOURCES** - Google Analytics + Stripe API integration!

## Usage

### Real-Time Analytics (NEW!)

```yaml
# Analyze with real Stripe data
- use samwell-tarly analyze_revenue:
    period: "last_30_days"
    include_metrics: ["mrr", "arr", "churn"]
```

```yaml
# Forecast with historical data
- use samwell-tarly generate_forecast:
    metric: "revenue"
    days: 90
    method: "linear"
```

### Template Mode (Fallback)

```yaml
# Use templates when no API keys
- use samwell-tarly analyze_performance:
    brief: "Q1 marketing performance"
    # No API keys = template mode
```

## Setup

### 1. Google Analytics (Optional)

```bash
# Set GA4 Property ID
export GA_PROPERTY_ID="123456789"

# Path to service account JSON
export GA_CREDENTIALS="/path/to/service-account.json"
```

### 2. Stripe (Optional)

```bash
# Set Stripe API key
export STRIPE_API_KEY="sk_live_..."
# OR for test data
export STRIPE_API_KEY="sk_test_..."
```

## Tools

### analyze_performance
Analyze overall performance with real data.

**Input:**
```json
{
  "brief": "Analyze Q1 marketing performance",
  "include_channels": true,
  "date_range": "last_30_days"
}
```

**Output (With API keys):**
```json
{
  "report": "# Performance Analysis (LIVE DATA)...",
  "mode": "live_data",
  "sources": ["stripe", "google_analytics"],
  "confidence": "high",
  "metrics": {
    "revenue": 125000,
    "transactions": 450,
    "conversion_rate": 3.2
  }
}
```

**Output (Template mode):**
```json
{
  "report": "# Performance Analysis (TEMPLATE MODE)...",
  "mode": "template",
  "confidence": "medium"
}
```

### analyze_revenue
Deep dive into revenue metrics (requires Stripe).

**Input:**
```json
{
  "period": "last_30_days",
  "include_churn": true
}
```

### generate_forecast
Predict future metrics.

**Input:**
```json
{
  "metric": "revenue",
  "days": 90,
  "method": "linear"
}
```

### get_data_sources
Check available data sources.

**Input:** None

**Output:**
```json
{
  "available_sources": {
    "stripe": {
      "connected": true,
      "data_available": ["revenue", "transactions", "mrr"]
    },
    "google_analytics": {
      "connected": false,
      "reason": "GA_PROPERTY_ID not set"
    }
  }
}
```

## Configuration

```json
{
  "skills": {
    "samwell-tarly": {
      "enabled": true,
      "data_sources": {
        "stripe": {
          "enabled": true,
          "api_key_env": "STRIPE_API_KEY"
        },
        "google_analytics": {
          "enabled": true,
          "property_id_env": "GA_PROPERTY_ID",
          "credentials_env": "GA_CREDENTIALS"
        }
      },
      "fallback_to_template": true
    }
  }
}
```

## Environment Variables

```bash
# Stripe (for revenue data)
export STRIPE_API_KEY="sk_live_..."

# Google Analytics (for traffic data)
export GA_PROPERTY_ID="123456789"
export GA_CREDENTIALS="/path/to/credentials.json"
```

## Implementation Status

| Feature | Status | Mode |
|---------|--------|------|
| Stripe API Integration | ✅ LIVE | Real revenue data |
| Google Analytics Setup | ✅ LIVE | Framework ready |
| Real-time Metrics | ✅ LIVE | When APIs connected |
| Forecasting | ✅ LIVE | Linear projection |
| Template Fallback | ✅ LIVE | No API keys |
| Advanced Analytics | ⏳ Phase 2 | ML-based forecasting |
| Custom Dashboards | ⏳ Phase 2 | Visualization |

## Agent Personality

- **Role:** Data Analyst, Forecaster, Researcher
- **Style:** Thorough, honest, evidence-based, humble
- **Quote:** "The numbers have been analyzed with care."

## Author

Marketing HQ Team
