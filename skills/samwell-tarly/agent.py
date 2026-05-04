#!/usr/bin/env python3
"""
Samwell Tarly - Data Analyst
Analyzes performance metrics with real analytics data.
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from core.agent_workers import SamWorker

class SamwellTarlySkill:
    """OpenClaw Skill Wrapper for Samwell Tarly"""
    
    def __init__(self):
        self.worker = SamWorker()
        self.stripe_available = self.worker.stripe_enabled
        self.ga_available = self.worker.ga_enabled
    
    def analyze_performance(self, brief: str, include_channels: bool = True,
                           date_range: str = "last_30_days") -> dict:
        """
        Analyze performance metrics.
        
        Args:
            brief: What to analyze
            include_channels: Break down by channel
            date_range: Time period to analyze
            
        Returns:
            dict: Performance report with metadata
        """
        # Build enhanced description
        enhanced_brief = f"{brief}\n\nDate Range: {date_range}"
        if include_channels:
            enhanced_brief += "\nInclude channel breakdown: Yes"
        
        # Generate analysis
        report = self.worker._analyze_performance_intelligent(enhanced_brief)
        
        # Determine mode
        if self.stripe_available or self.ga_available:
            mode = "live_data"
            confidence = "high"
            sources = []
            if self.stripe_available:
                sources.append("stripe")
            if self.ga_available:
                sources.append("google_analytics")
        else:
            mode = "template"
            confidence = "medium"
            sources = ["template-based"]
        
        return {
            "report": report,
            "brief": brief,
            "mode": mode,
            "sources": sources,
            "confidence": confidence,
            "date_range": date_range,
            "stripe_connected": self.stripe_available,
            "ga_connected": self.ga_available
        }
    
    def analyze_revenue(self, period: str = "last_30_days",
                       include_churn: bool = False) -> dict:
        """
        Analyze revenue metrics (requires Stripe).
        
        Args:
            period: Time period (last_7_days, last_30_days, last_90_days)
            include_churn: Include churn analysis
            
        Returns:
            dict: Revenue analysis
        """
        if not self.stripe_available:
            return {
                "error": "Stripe not configured",
                "message": "Set STRIPE_API_KEY environment variable",
                "setup_instructions": [
                    "1. Get API key from https://dashboard.stripe.com/apikeys",
                    "2. Set STRIPE_API_KEY environment variable"
                ]
            }
        
        # Fetch real Stripe data
        stripe_data = self.worker._fetch_stripe_metrics()
        
        if stripe_data:
            report = self.worker._build_revenue_report(
                f"Revenue analysis for {period}",
                stripe_data
            )
            
            return {
                "report": report,
                "mode": "live_data",
                "source": "stripe",
                "period": period,
                "metrics": {
                    "total_revenue": stripe_data.get("revenue", 0),
                    "transactions": stripe_data.get("transactions", 0),
                    "currency": stripe_data.get("currency", "USD")
                },
                "confidence": "high"
            }
        else:
            return {
                "error": "Failed to fetch Stripe data",
                "message": "Check STRIPE_API_KEY is valid"
            }
    
    def generate_forecast(self, metric: str = "revenue", days: int = 90,
                         method: str = "linear") -> dict:
        """
        Generate forecast for a metric.
        
        Args:
            metric: Metric to forecast (revenue, users, etc.)
            days: Days to forecast
            method: Forecasting method (linear, moving_average)
            
        Returns:
            dict: Forecast report
        """
        # Try to get historical data
        historical = self.worker._fetch_historical_data(metric)
        
        if historical and len(historical) >= 2:
            report = self.worker._build_real_forecast(metric, historical)
            mode = "data_driven"
            confidence = "medium-high"
        else:
            report = self.worker._generate_forecast_template(metric)
            mode = "template"
            confidence = "medium"
        
        return {
            "report": report,
            "metric": metric,
            "forecast_days": days,
            "method": method,
            "mode": mode,
            "historical_data_points": len(historical),
            "confidence": confidence
        }
    
    def get_data_sources(self) -> dict:
        """Check available data sources and their status."""
        sources = {
            "stripe": {
                "connected": self.stripe_available,
                "data_available": ["revenue", "transactions", "mrr", "arr"] if self.stripe_available else [],
                "setup_requirement": "STRIPE_API_KEY" if not self.stripe_available else None
            },
            "google_analytics": {
                "connected": self.ga_available,
                "data_available": ["traffic", "users", "sessions", "conversions"] if self.ga_available else [],
                "setup_requirement": "GA_PROPERTY_ID and GA_CREDENTIALS" if not self.ga_available else None
            }
        }
        
        connected_count = sum(1 for s in sources.values() if s["connected"])
        
        return {
            "sources": sources,
            "connected_count": connected_count,
            "total_sources": len(sources),
            "fallback_available": True,
            "message": f"{connected_count}/{len(sources)} data sources connected"
        }
    
    def calculate_cac(self, marketing_spend: float, new_customers: int) -> dict:
        """
        Calculate Customer Acquisition Cost.
        
        Args:
            marketing_spend: Total marketing spend
            new_customers: Number of new customers acquired
            
        Returns:
            dict: CAC analysis
        """
        if new_customers <= 0:
            return {"error": "New customers must be > 0"}
        
        cac = marketing_spend / new_customers
        
        return {
            "cac": round(cac, 2),
            "marketing_spend": marketing_spend,
            "new_customers": new_customers,
            "formula": "CAC = Marketing Spend / New Customers",
            "calculation": f"${marketing_spend:,.2f} / {new_customers} = ${cac:,.2f}",
            "benchmark": "$42 (industry average for SaaS)",
            "status": "healthy" if cac < 50 else "review"
        }
    
    def calculate_ltv(self, arpu: float, gross_margin: float = 0.7,
                     churn_rate: float = 0.05) -> dict:
        """
        Calculate Customer Lifetime Value.
        
        Args:
            arpu: Average Revenue Per User (monthly)
            gross_margin: Gross margin percentage (0.0-1.0)
            churn_rate: Monthly churn rate (0.0-1.0)
            
        Returns:
            dict: LTV analysis
        """
        if churn_rate <= 0:
            return {"error": "Churn rate must be > 0"}
        
        ltv = (arpu * gross_margin) / churn_rate
        
        return {
            "ltv": round(ltv, 2),
            "arpu_monthly": arpu,
            "gross_margin": f"{gross_margin*100:.0f}%",
            "churn_rate_monthly": f"{churn_rate*100:.1f}%",
            "formula": "LTV = (ARPU × Gross Margin) / Churn Rate",
            "calculation": f"(${arpu} × {gross_margin}) / {churn_rate} = ${ltv:,.2f}",
            "benchmark": "$1,240 (industry average for SaaS)",
            "ltv_cac_ratio": "healthy" if ltv / 42 > 3 else "review"
        }


# Tool functions for OpenClaw
def analyze_performance(brief: str, include_channels: bool = True,
                       date_range: str = "last_30_days"):
    """Analyze performance metrics."""
    skill = SamwellTarlySkill()
    return skill.analyze_performance(brief, include_channels, date_range)

def analyze_revenue(period: str = "last_30_days", include_churn: bool = False):
    """Analyze revenue metrics."""
    skill = SamwellTarlySkill()
    return skill.analyze_revenue(period, include_churn)

def generate_forecast(metric: str = "revenue", days: int = 90, method: str = "linear"):
    """Generate forecast."""
    skill = SamwellTarlySkill()
    return skill.generate_forecast(metric, days, method)

def get_data_sources():
    """Check data sources."""
    skill = SamwellTarlySkill()
    return skill.get_data_sources()

def calculate_cac(marketing_spend: float, new_customers: int):
    """Calculate CAC."""
    skill = SamwellTarlySkill()
    return skill.calculate_cac(marketing_spend, new_customers)

def calculate_ltv(arpu: float, gross_margin: float = 0.7, churn_rate: float = 0.05):
    """Calculate LTV."""
    skill = SamwellTarlySkill()
    return skill.calculate_ltv(arpu, gross_margin, churn_rate)


if __name__ == "__main__":
    skill = SamwellTarlySkill()
    print("📚 Samwell Tarly - Data Sources:")
    print(skill.get_data_sources())
    print()
    print("CAC Calculation:")
    print(skill.calculate_cac(5000, 120))
