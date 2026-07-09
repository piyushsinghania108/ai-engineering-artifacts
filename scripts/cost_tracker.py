#!/usr/bin/env python3
"""
Cost Tracking Module
====================
Calculates and logs token usage and estimated costs for AI service requests.

Usage:
    from cost_tracker import CostTracker
    tracker = CostTracker()
    cost = tracker.calculate(model="gpt-4o", input_tokens=1500, output_tokens=500)
    tracker.log(request_id="abc-123", cost=cost)
"""

from __future__ import annotations

import json
import logging
import os
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any

logger = logging.getLogger("cost-tracker")

# ---------------------------------------------------------------------------
# Model Pricing (USD per 1M tokens) — Update as pricing changes
# ---------------------------------------------------------------------------

MODEL_PRICING: dict[str, dict[str, float]] = {
    # OpenAI Models
    "gpt-4o-2026-03": {"input": 2.50, "output": 10.00},
    "gpt-4o": {"input": 2.50, "output": 10.00},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "gpt-4-turbo": {"input": 10.00, "output": 30.00},
    "gpt-3.5-turbo": {"input": 0.50, "output": 1.50},
    "o1": {"input": 15.00, "output": 60.00},
    "o1-mini": {"input": 3.00, "output": 12.00},
    "o3-mini": {"input": 1.10, "output": 4.40},

    # Anthropic Models
    "claude-4-opus": {"input": 15.00, "output": 75.00},
    "claude-4-sonnet": {"input": 3.00, "output": 15.00},
    "claude-3.5-sonnet": {"input": 3.00, "output": 15.00},
    "claude-3.5-haiku": {"input": 0.80, "output": 4.00},

    # Embedding Models
    "text-embedding-3-large": {"input": 0.13, "output": 0.0},
    "text-embedding-3-small": {"input": 0.02, "output": 0.0},
    "text-embedding-ada-002": {"input": 0.10, "output": 0.0},

    # Self-hosted (estimated infrastructure cost per 1M tokens)
    "llama-4": {"input": 0.20, "output": 0.20},
    "llama-4-maverick": {"input": 0.25, "output": 0.25},
    "mistral-large": {"input": 0.25, "output": 0.25},
    "qwen-2.5": {"input": 0.15, "output": 0.15},

    # Judge/Evaluation Models
    "gpt-4o-mini-judge": {"input": 0.15, "output": 0.60},
}

# External service costs (per call)
EXTERNAL_COSTS: dict[str, float] = {
    "cohere-rerank-v3": 0.002,  # Per rerank call
    "pinecone-query": 0.0001,   # Per query
    "pgvector-query": 0.00001,  # Estimated infra cost per query
}


# ---------------------------------------------------------------------------
# Cost Models
# ---------------------------------------------------------------------------

@dataclass
class CostBreakdown:
    """Detailed cost breakdown for a single request."""
    model_id: str
    input_tokens: int
    output_tokens: int
    input_cost_usd: float
    output_cost_usd: float
    retrieval_cost_usd: float = 0.0
    evaluation_cost_usd: float = 0.0
    tool_cost_usd: float = 0.0
    reranker_cost_usd: float = 0.0
    total_cost_usd: float = 0.0
    cache_hit: bool = False
    cache_savings_usd: float = 0.0
    pricing_version: str = "2026-07"
    timestamp: str = ""

    def __post_init__(self):
        self.total_cost_usd = round(
            self.input_cost_usd + self.output_cost_usd +
            self.retrieval_cost_usd + self.evaluation_cost_usd +
            self.tool_cost_usd + self.reranker_cost_usd,
            6,
        )
        if not self.timestamp:
            self.timestamp = datetime.now(timezone.utc).isoformat()


@dataclass
class CostBudget:
    """Budget tracking for a service or time period."""
    daily_budget_usd: float = 500.0
    monthly_budget_usd: float = 10000.0
    per_query_limit_usd: float = 0.10
    daily_spend_usd: float = 0.0
    monthly_spend_usd: float = 0.0
    queries_today: int = 0
    queries_this_month: int = 0
    last_reset_daily: str = ""
    last_reset_monthly: str = ""


# ---------------------------------------------------------------------------
# Cost Tracker
# ---------------------------------------------------------------------------

class CostTracker:
    """Track and manage AI service costs."""

    def __init__(self, pricing: dict | None = None, external_costs: dict | None = None):
        self.pricing = pricing or MODEL_PRICING
        self.external_costs = external_costs or EXTERNAL_COSTS
        self._log: list[dict[str, Any]] = []
        self._budgets: dict[str, CostBudget] = {}

    def get_pricing(self, model_id: str) -> dict[str, float]:
        """Get pricing for a model. Falls back to default if not found."""
        if model_id in self.pricing:
            return self.pricing[model_id]

        # Try partial match
        for key in self.pricing:
            if key in model_id or model_id in key:
                return self.pricing[key]

        logger.warning(f"No pricing found for model '{model_id}'. Using default.")
        return {"input": 3.00, "output": 15.00}  # Conservative default

    def calculate(
        self,
        model_id: str,
        input_tokens: int,
        output_tokens: int,
        retrieval_calls: int = 0,
        retrieval_store: str = "pgvector-query",
        evaluation_tokens: int = 0,
        evaluation_model: str = "gpt-4o-mini",
        reranker_calls: int = 0,
        reranker_model: str = "cohere-rerank-v3",
        tool_calls: int = 0,
        tool_cost_per_call: float = 0.0,
        cache_hit: bool = False,
    ) -> CostBreakdown:
        """Calculate the cost breakdown for a request."""

        pricing = self.get_pricing(model_id)

        # LLM costs
        input_cost = (input_tokens / 1_000_000) * pricing["input"]
        output_cost = (output_tokens / 1_000_000) * pricing["output"]

        # If cache hit, the generation cost is zero
        cache_savings = 0.0
        if cache_hit:
            cache_savings = input_cost + output_cost
            input_cost = 0.0
            output_cost = 0.0

        # Retrieval cost
        retrieval_cost = 0.0
        if retrieval_calls > 0:
            per_call = self.external_costs.get(retrieval_store, 0.0001)
            retrieval_cost = retrieval_calls * per_call

        # Evaluation cost (judge model)
        eval_cost = 0.0
        if evaluation_tokens > 0:
            eval_pricing = self.get_pricing(evaluation_model)
            eval_cost = (evaluation_tokens / 1_000_000) * eval_pricing["input"]

        # Reranker cost
        reranker_cost = 0.0
        if reranker_calls > 0:
            per_call = self.external_costs.get(reranker_model, 0.002)
            reranker_cost = reranker_calls * per_call

        # Tool cost
        tool_total = tool_calls * tool_cost_per_call

        return CostBreakdown(
            model_id=model_id,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            input_cost_usd=round(input_cost, 6),
            output_cost_usd=round(output_cost, 6),
            retrieval_cost_usd=round(retrieval_cost, 6),
            evaluation_cost_usd=round(eval_cost, 6),
            tool_cost_usd=round(tool_total, 6),
            reranker_cost_usd=round(reranker_cost, 6),
            cache_hit=cache_hit,
            cache_savings_usd=round(cache_savings, 6),
        )

    def log(self, request_id: str, cost: CostBreakdown, metadata: dict | None = None) -> None:
        """Log a cost entry."""
        entry = {
            "request_id": request_id,
            **asdict(cost),
            "metadata": metadata or {},
        }
        self._log.append(entry)
        logger.info("COST | request_id=%s | total=$%.6f | model=%s", request_id, cost.total_cost_usd, cost.model_id)

    def check_budget(self, service: str, cost: CostBreakdown, budget: CostBudget) -> dict[str, Any]:
        """Check if a request would exceed budget limits."""
        # Per-query limit
        if cost.total_cost_usd > budget.per_query_limit_usd:
            return {
                "allowed": False,
                "reason": "per_query_limit_exceeded",
                "cost": cost.total_cost_usd,
                "limit": budget.per_query_limit_usd,
            }

        # Daily budget
        if budget.daily_spend_usd + cost.total_cost_usd > budget.daily_budget_usd:
            return {
                "allowed": False,
                "reason": "daily_budget_exceeded",
                "current_spend": budget.daily_spend_usd,
                "budget": budget.daily_budget_usd,
            }

        return {"allowed": True}

    def get_summary(self, period: str = "daily") -> dict[str, Any]:
        """Get cost summary for the logged entries."""
        if not self._log:
            return {"total_cost_usd": 0.0, "total_requests": 0}

        total_cost = sum(e["total_cost_usd"] for e in self._log)
        total_savings = sum(e.get("cache_savings_usd", 0) for e in self._log)
        avg_cost = total_cost / len(self._log)

        model_costs: dict[str, float] = {}
        for entry in self._log:
            model = entry["model_id"]
            model_costs[model] = model_costs.get(model, 0) + entry["total_cost_usd"]

        return {
            "total_cost_usd": round(total_cost, 4),
            "total_requests": len(self._log),
            "avg_cost_per_request": round(avg_cost, 6),
            "cache_savings_usd": round(total_savings, 4),
            "cost_by_model": {k: round(v, 4) for k, v in model_costs.items()},
        }

    def export_log(self, filepath: str) -> None:
        """Export cost log to JSON file."""
        with open(filepath, "w") as f:
            json.dump(self._log, f, indent=2, default=str)
        logger.info("Cost log exported: %s (%d entries)", filepath, len(self._log))


# ---------------------------------------------------------------------------
# Convenience Functions
# ---------------------------------------------------------------------------

def calculate_cost(model_id: str, input_tokens: int, output_tokens: int) -> float:
    """Quick cost calculation — returns total USD."""
    tracker = CostTracker()
    breakdown = tracker.calculate(model_id, input_tokens, output_tokens)
    return breakdown.total_cost_usd


def format_cost_report(summary: dict[str, Any]) -> str:
    """Format a cost summary as a readable string."""
    lines = [
        "=" * 40,
        "Cost Summary",
        "=" * 40,
        f"Total Cost:     ${summary['total_cost_usd']:.4f}",
        f"Total Requests: {summary['total_requests']}",
        f"Avg Cost/Req:   ${summary['avg_cost_per_request']:.6f}",
        f"Cache Savings:  ${summary['cache_savings_usd']:.4f}",
        "",
        "By Model:",
    ]
    for model, cost in summary.get("cost_by_model", {}).items():
        lines.append(f"  {model:30s} ${cost:.4f}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Example Usage
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    tracker = CostTracker()

    # Simulate a RAG query
    cost = tracker.calculate(
        model_id="gpt-4o-2026-03",
        input_tokens=2500,
        output_tokens=350,
        retrieval_calls=1,
        evaluation_tokens=800,
        evaluation_model="gpt-4o-mini",
        reranker_calls=1,
    )

    tracker.log(request_id="demo-001", cost=cost)

    # Simulate a cache hit
    cached_cost = tracker.calculate(
        model_id="gpt-4o-2026-03",
        input_tokens=2500,
        output_tokens=350,
        cache_hit=True,
    )
    tracker.log(request_id="demo-002", cost=cached_cost)

    summary = tracker.get_summary()
    print(format_cost_report(summary))
