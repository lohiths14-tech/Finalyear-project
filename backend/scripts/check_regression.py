#!/usr/bin/env python3
"""
Benchmark regression detection script.

Compares current benchmarks against a baseline and reports regressions.
"""

import argparse
import json
import sys
from pathlib import Path


def load_benchmark(path: str) -> dict:
    """Load benchmark data from JSON file."""
    with open(path) as f:
        return json.load(f)


def check_regression(
    current: dict,
    baseline: dict,
    threshold_percent: float = 10.0,
) -> dict:
    """
    Check for performance regressions between current and baseline.
    
    Args:
        current: Current benchmark data
        baseline: Baseline benchmark data
        threshold_percent: Percentage threshold for reporting regression
        
    Returns:
        Dict with regression info
    """
    regressions = []
    improvements = []
    
    # Check inference latency
    if "inference_latency" in current and "inference_latency" in baseline:
        current_leaf = current["inference_latency"]["leaf_median_ms"]
        baseline_leaf = baseline["inference_latency"]["leaf_median_ms"]
        
        diff = (current_leaf - baseline_leaf) / baseline_leaf * 100
        if diff > threshold_percent:
            regressions.append({
                "metric": "leaf_inference_latency",
                "baseline": baseline_leaf,
                "current": current_leaf,
                "regression_percent": round(diff, 2),
            })
        elif diff < -threshold_percent:
            improvements.append({
                "metric": "leaf_inference_latency",
                "baseline": baseline_leaf,
                "current": current_leaf,
                "improvement_percent": round(abs(diff), 2),
            })
    
    # Check memory usage
    if "memory_usage" in current and "memory_usage" in baseline:
        current_mem = current["memory_usage"]["peak_mb"]
        baseline_mem = baseline["memory_usage"]["peak_mb"]
        
        diff = (current_mem - baseline_mem) / baseline_mem * 100
        if diff > threshold_percent:
            regressions.append({
                "metric": "memory_usage",
                "baseline": baseline_mem,
                "current": current_mem,
                "regression_percent": round(diff, 2),
            })
    
    # Check model size
    if "model_sizes" in current and "model_sizes" in baseline:
        current_pt = current["model_sizes"].get("pytorch_mb", 0)
        baseline_pt = baseline["model_sizes"].get("pytorch_mb", 0)
        
        diff = (current_pt - baseline_pt) / baseline_pt * 100
        if diff > threshold_percent:
            regressions.append({
                "metric": "model_size_pytorch",
                "baseline": baseline_pt,
                "current": current_pt,
                "regression_percent": round(diff, 2),
            })
    
    return {
        "regressions": regressions,
        "improvements": improvements,
        "has_regressions": len(regressions) > 0,
    }


def main():
    parser = argparse.ArgumentParser(description="Check for benchmark regressions")
    parser.add_argument("--current", required=True, help="Path to current benchmark JSON")
    parser.add_argument("--baseline", required=True, help="Path to baseline benchmark JSON")
    parser.add_argument("--threshold", type=float, default=10.0, help="Regression threshold %")
    
    args = parser.parse_args()
    
    current = load_benchmark(args.current)
    baseline = load_benchmark(args.baseline)
    
    result = check_regression(current, baseline, args.threshold)
    
    # Output JSON
    print(json.dumps(result, indent=2))
    
    # Exit code
    if result["has_regressions"]:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()