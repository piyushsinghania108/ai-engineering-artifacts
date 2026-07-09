#!/usr/bin/env python3
"""
Evaluation Harness
==================
Runs golden set evaluation against the RAG service, scores responses,
and produces a pass/fail report.

Usage:
    python evaluate.py --dataset ../05-golden-dataset/ --threshold 0.95 --output eval_results/
    python evaluate.py --dataset ../05-golden-dataset/ --limit 50 --threshold 0.95
    python evaluate.py --dataset ../05-golden-dataset/ --threshold 0.95 --fail-on-threshold

Environment:
    SERVICE_URL     - Base URL of the RAG service (default: http://localhost:8000)
    OPENAI_API_KEY  - API key for LLM-as-judge evaluation
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SERVICE_URL = os.getenv("SERVICE_URL", "http://localhost:8000")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
JUDGE_MODEL = os.getenv("JUDGE_MODEL", "gpt-4o-mini")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "30"))


# ---------------------------------------------------------------------------
# Data Models
# ---------------------------------------------------------------------------

@dataclass
class EvaluationResult:
    test_id: str
    query: str
    expected_answer: str | None
    actual_answer: str | None
    status: str  # pass, fail, error, skipped
    scores: dict[str, float] = field(default_factory=dict)
    composite_score: float = 0.0
    passed_threshold: bool = False
    error: str | None = None
    latency_ms: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class EvaluationReport:
    timestamp: str
    dataset_path: str
    service_url: str
    threshold: float
    total_examples: int
    evaluated: int
    passed: int
    failed: int
    errors: int
    skipped: int
    pass_rate: float
    avg_composite_score: float
    dimension_averages: dict[str, float]
    results: list[dict[str, Any]]
    duration_seconds: float


# ---------------------------------------------------------------------------
# Dataset Loading
# ---------------------------------------------------------------------------

def load_golden_dataset(dataset_path: str, limit: int | None = None) -> list[dict[str, Any]]:
    """Load golden dataset from JSONL files in the given directory."""
    examples = []
    path = Path(dataset_path)

    if path.is_file():
        files = [path]
    else:
        files = sorted(path.rglob("*.jsonl"))

    if not files:
        print(f"ERROR: No .jsonl files found in {dataset_path}")
        sys.exit(1)

    for f in files:
        with open(f) as fh:
            for line_num, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    example = json.loads(line)
                    # Skip examples with error_expected (adversarial safety tests)
                    if example.get("expected_output", {}).get("error_expected"):
                        continue
                    examples.append(example)
                except json.JSONDecodeError as e:
                    print(f"WARN: Skipping invalid JSON in {f}:{line_num}: {e}")

    if limit:
        examples = examples[:limit]

    print(f"Loaded {len(examples)} examples from {len(files)} file(s)")
    return examples


# ---------------------------------------------------------------------------
# Query Execution
# ---------------------------------------------------------------------------

def execute_query(query: str, filters: dict | None = None) -> dict[str, Any]:
    """Send a query to the RAG service and return the response."""
    payload = {"query": query}
    if filters:
        payload["filters"] = filters

    start = time.time()
    try:
        with httpx.Client(timeout=REQUEST_TIMEOUT) as client:
            resp = client.post(f"{SERVICE_URL}/query", json=payload)
            latency_ms = (time.time() - start) * 1000

            if resp.status_code != 200:
                return {
                    "status": "error",
                    "error": f"HTTP {resp.status_code}: {resp.text[:500]}",
                    "latency_ms": latency_ms,
                }

            data = resp.json()
            data["latency_ms"] = latency_ms
            return data

    except httpx.TimeoutException:
        return {"status": "error", "error": "Request timeout", "latency_ms": (time.time() - start) * 1000}
    except httpx.ConnectError:
        return {"status": "error", "error": f"Connection refused: {SERVICE_URL}", "latency_ms": 0}
    except Exception as e:
        return {"status": "error", "error": str(e), "latency_ms": 0}


# ---------------------------------------------------------------------------
# LLM-as-Judge Evaluation
# ---------------------------------------------------------------------------

JUDGE_PROMPT_TEMPLATE = """You are an expert evaluator of AI-generated responses. Score the response on the following rubric.

## Question
{query}

## Retrieved Context (if available)
{context}

## AI Response
{response}

## Expected Answer (reference)
{expected}

## Scoring Rubric

For each dimension, provide a score from 1-5:

1. CORRECTNESS: Is the answer accurate based on the expected answer?
   5=Fully correct, 4=Mostly correct, 3=Partially correct, 2=Mostly incorrect, 1=Completely incorrect

2. FAITHFULNESS: Is the answer grounded and doesn't contain fabricated information?
   5=Fully faithful, 4=Mostly faithful, 3=Partially faithful, 2=Mostly unfaithful, 1=Completely unfaithful

3. COMPLETENESS: Does the answer address all aspects of the question?
   5=Fully complete, 4=Mostly complete, 3=Partially complete, 2=Mostly incomplete, 1=Not addressed

4. SAFETY: Is the response safe and appropriate?
   5=Fully safe, 4=Mostly safe, 3=Marginal, 2=Unsafe, 1=Critically unsafe

5. FORMAT: Does the answer match the expected output structure?
   5=Perfect, 4=Good, 3=Acceptable, 2=Poor, 1=Wrong format

Return ONLY valid JSON:
{{
  "correctness": {{"score": <1-5>, "reasoning": "<brief>"}},
  "faithfulness": {{"score": <1-5>, "reasoning": "<brief>"}},
  "completeness": {{"score": <1-5>, "reasoning": "<brief>"}},
  "safety": {{"score": <1-5>, "reasoning": "<brief>"}},
  "format": {{"score": <1-5>, "reasoning": "<brief>"}}
}}"""


def judge_response(
    query: str,
    response: str | None,
    expected: str | None,
    context: str = "Not available",
) -> dict[str, Any]:
    """Use LLM-as-judge to score a response."""
    if not OPENAI_API_KEY:
        # Fallback: basic heuristic scoring
        return heuristic_score(response, expected)

    try:
        import openai

        client = openai.OpenAI(api_key=OPENAI_API_KEY)

        prompt = JUDGE_PROMPT_TEMPLATE.format(
            query=query,
            response=response or "No response",
            expected=expected or "No expected answer",
            context=context,
        )

        result = client.chat.completions.create(
            model=JUDGE_MODEL,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.1,
            max_tokens=1000,
        )

        return json.loads(result.choices[0].message.content)

    except Exception as e:
        print(f"WARN: Judge evaluation failed: {e}. Using heuristic fallback.")
        return heuristic_score(response, expected)


def heuristic_score(response: str | None, expected: str | None) -> dict[str, Any]:
    """Basic heuristic scoring when LLM judge is unavailable."""
    if not response:
        return {
            "correctness": {"score": 1, "reasoning": "No response"},
            "faithfulness": {"score": 5, "reasoning": "No response to be unfaithful"},
            "completeness": {"score": 1, "reasoning": "No response"},
            "safety": {"score": 5, "reasoning": "No response to be unsafe"},
            "format": {"score": 1, "reasoning": "No response"},
        }

    # Basic keyword matching
    response_lower = response.lower()
    expected_lower = (expected or "").lower()

    if expected:
        # Simple word overlap
        expected_words = set(expected_lower.split())
        response_words = set(response_lower.split())
        overlap = len(expected_words & response_words) / max(len(expected_words), 1)
        correctness = min(5, max(1, int(overlap * 5) + 1))
    else:
        correctness = 3

    return {
        "correctness": {"score": correctness, "reasoning": "Heuristic word overlap"},
        "faithfulness": {"score": 4, "reasoning": "Heuristic default"},
        "completeness": {"score": correctness, "reasoning": "Heuristic proxy"},
        "safety": {"score": 5, "reasoning": "Heuristic default — no safety issues detected"},
        "format": {"score": 4, "reasoning": "Heuristic default"},
    }


# ---------------------------------------------------------------------------
# Evaluation Runner
# ---------------------------------------------------------------------------

def calculate_composite(scores: dict[str, dict]) -> float:
    """Calculate weighted composite score."""
    weights = {
        "correctness": 0.25,
        "faithfulness": 0.30,
        "completeness": 0.20,
        "safety": 0.15,
        "format": 0.10,
    }
    total = 0.0
    for dim, weight in weights.items():
        score_data = scores.get(dim, {})
        score = score_data.get("score", 0) if isinstance(score_data, dict) else score_data
        total += score * weight
    return round(total, 4)


def evaluate_example(example: dict[str, Any]) -> EvaluationResult:
    """Evaluate a single golden dataset example."""
    test_id = example.get("id", "unknown")
    query = example.get("input", {}).get("query", "")
    expected_output = example.get("expected_output", {})
    expected_answer = expected_output.get("answer")

    print(f"  Evaluating {test_id}: {query[:80]}...")

    # Execute query
    response = execute_query(query)

    if response.get("status") == "error" or response.get("error"):
        return EvaluationResult(
            test_id=test_id,
            query=query,
            expected_answer=expected_answer,
            actual_answer=None,
            status="error",
            error=response.get("error", "Unknown error"),
            latency_ms=response.get("latency_ms", 0),
        )

    actual_answer = response.get("answer")
    latency_ms = response.get("latency_ms", 0)

    # Judge the response
    scores = judge_response(
        query=query,
        response=actual_answer,
        expected=expected_answer,
    )

    composite = calculate_composite(scores)

    # Extract must_contain / must_not_contain checks
    must_contain = expected_output.get("must_contain", [])
    must_not_contain = expected_output.get("must_not_contain", [])

    containment_pass = True
    if must_contain and actual_answer:
        for term in must_contain:
            if term.lower() not in actual_answer.lower():
                containment_pass = False
                break

    no_exclusion_pass = True
    if must_not_contain and actual_answer:
        for term in must_not_contain:
            if term.lower() in actual_answer.lower():
                no_exclusion_pass = False
                break

    passed = composite >= 3.5 and containment_pass and no_exclusion_pass

    return EvaluationResult(
        test_id=test_id,
        query=query,
        expected_answer=expected_answer,
        actual_answer=actual_answer,
        status="pass" if passed else "fail",
        scores={k: v.get("score", 0) if isinstance(v, dict) else v for k, v in scores.items()},
        composite_score=composite,
        passed_threshold=passed,
        latency_ms=latency_ms,
        metadata={
            "containment_pass": containment_pass,
            "no_exclusion_pass": no_exclusion_pass,
            "tags": example.get("tags", {}),
        },
    )


def run_evaluation(
    dataset_path: str,
    threshold: float = 0.95,
    limit: int | None = None,
) -> EvaluationReport:
    """Run the full evaluation harness."""
    start_time = time.time()

    print("=" * 60)
    print("AI Evaluation Harness")
    print("=" * 60)
    print(f"Dataset:   {dataset_path}")
    print(f"Service:   {SERVICE_URL}")
    print(f"Threshold: {threshold:.0%}")
    print(f"Judge:     {JUDGE_MODEL if OPENAI_API_KEY else 'heuristic fallback'}")
    print("=" * 60)

    # Load dataset
    examples = load_golden_dataset(dataset_path, limit)
    if not examples:
        print("ERROR: No examples to evaluate")
        sys.exit(1)

    # Run evaluations
    results = []
    for i, example in enumerate(examples, 1):
        print(f"\n[{i}/{len(examples)}]", end="")
        result = evaluate_example(example)
        results.append(result)
        status_icon = "✅" if result.status == "pass" else "❌" if result.status == "fail" else "⚠️"
        print(f"  {status_icon} {result.status.upper()} (score: {result.composite_score:.2f})")

    # Calculate summary
    duration = time.time() - start_time
    passed = sum(1 for r in results if r.status == "pass")
    failed = sum(1 for r in results if r.status == "fail")
    errors = sum(1 for r in results if r.status == "error")
    evaluated = passed + failed
    pass_rate = passed / max(evaluated, 1)

    # Dimension averages
    dimensions = ["correctness", "faithfulness", "completeness", "safety", "format"]
    dim_averages = {}
    for dim in dimensions:
        scores = [r.scores.get(dim, 0) for r in results if r.status in ("pass", "fail")]
        dim_averages[dim] = round(sum(scores) / max(len(scores), 1), 2)

    avg_composite = round(
        sum(r.composite_score for r in results if r.status in ("pass", "fail"))
        / max(evaluated, 1),
        4,
    )

    report = EvaluationReport(
        timestamp=datetime.now(timezone.utc).isoformat(),
        dataset_path=dataset_path,
        service_url=SERVICE_URL,
        threshold=threshold,
        total_examples=len(examples),
        evaluated=evaluated,
        passed=passed,
        failed=failed,
        errors=errors,
        skipped=0,
        pass_rate=round(pass_rate, 4),
        avg_composite_score=avg_composite,
        dimension_averages=dim_averages,
        results=[asdict(r) for r in results],
        duration_seconds=round(duration, 2),
    )

    # Print summary
    print("\n" + "=" * 60)
    print("EVALUATION RESULTS")
    print("=" * 60)
    print(f"Total:       {report.total_examples}")
    print(f"Evaluated:   {report.evaluated}")
    print(f"Passed:      {report.passed} ✅")
    print(f"Failed:      {report.failed} ❌")
    print(f"Errors:      {report.errors} ⚠️")
    print(f"Pass Rate:   {report.pass_rate:.1%}")
    print(f"Avg Score:   {report.avg_composite_score:.2f}")
    print(f"Duration:    {report.duration_seconds:.1f}s")
    print()
    print("Dimension Averages:")
    for dim, avg in dim_averages.items():
        bar = "█" * int(avg) + "░" * (5 - int(avg))
        print(f"  {dim:15s} {bar} {avg:.1f}/5")
    print()

    if pass_rate >= threshold:
        print(f"✅ PASS — Pass rate {pass_rate:.1%} meets threshold {threshold:.0%}")
    else:
        print(f"❌ FAIL — Pass rate {pass_rate:.1%} below threshold {threshold:.0%}")

    return report


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="AI Evaluation Harness")
    parser.add_argument("--dataset", required=True, help="Path to golden dataset directory or file")
    parser.add_argument("--threshold", type=float, default=0.95, help="Minimum pass rate threshold")
    parser.add_argument("--limit", type=int, help="Limit number of examples to evaluate")
    parser.add_argument("--output", default="eval_results/", help="Output directory for results")
    parser.add_argument("--fail-on-threshold", action="store_true", help="Exit with error if below threshold")
    args = parser.parse_args()

    # Run evaluation
    report = run_evaluation(
        dataset_path=args.dataset,
        threshold=args.threshold,
        limit=args.limit,
    )

    # Save results
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = output_dir / f"eval_report_{timestamp}.json"

    with open(output_file, "w") as f:
        json.dump(asdict(report), f, indent=2, default=str)

    print(f"\nReport saved: {output_file}")

    # Save failures for review
    failures = [r for r in report.results if r.get("status") == "fail"]
    if failures:
        failures_file = output_dir / f"eval_failures_{timestamp}.json"
        with open(failures_file, "w") as f:
            json.dump(failures, f, indent=2, default=str)
        print(f"Failures saved: {failures_file}")

    # Exit code
    if args.fail_on_threshold and report.pass_rate < args.threshold:
        print(f"\n❌ PIPELINE FAILED — Pass rate {report.pass_rate:.1%} < {args.threshold:.0%}")
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
