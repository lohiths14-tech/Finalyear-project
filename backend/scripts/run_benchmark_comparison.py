#!/usr/bin/env python3
"""
Run benchmark comparison against saved baseline.

Compares current benchmarks to baseline and updates baseline if improvements are made.
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import numpy as np


def load_json(path: str) -> dict:
    """Load JSON file."""
    with open(path) as f:
        return json.load(f)


def save_json(path: str, data: dict) -> None:
    """Save JSON file."""
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def compute_average_latency(latencies: list) -> dict:
    """Compute latency statistics."""
    arr = np.array(latencies)
    return {
        "mean_ms": round(float(np.mean(arr)), 2),
        "median_ms": round(float(np.median(arr)), 2),
        "p95_ms": round(float(np.percentile(arr, 95)), 2),
        "p99_ms": round(float(np.percentile(arr, 99)), 2),
        "min_ms": round(float(np.min(arr)), 2),
        "max_ms": round(float(np.max(arr)), 2),
    }


def main():
    parser = argparse.ArgumentParser(description="Run benchmark comparison")
    parser.add_argument("--output", default="benchmark_comparison.json", help="Output file")
    parser.add_argument("--update-baseline", action="store_true", help="Update baseline if improved")
    
    args = parser.parse_args()
    
    current_benchmark = Path("benchmarks_current.json")
    baseline_benchmark = Path("benchmarks_baseline.json")
    
    if not current_benchmark.exists():
        print("Current benchmark file not found. Run benchmarks first.")
        sys.exit(1)
    
    current = load_json(current_benchmark)
    
    # Load or create baseline
    if baseline_benchmark.exists():
        baseline = load_json(baseline_benchmark)
    else:
        print("No baseline found. Saving current as baseline.")
        baseline = current.copy()
        baseline["created_at"] = datetime.now().isoformat()
        save_json(baseline_benchmark, baseline)
        return 0
    
    # Compare metrics
    comparison = {
        "timestamp": datetime.now().isoformat(),
        "current": {
            "leaf_median_ms": current["inference_latency"]["leaf_median_ms"],
            "field_median_ms": current["inference_latency"]["field_median_ms"],
            "model_size_pytorch_mb": current["model_sizes"]["pytorch_mb"],
        },
        "baseline": {
            "leaf_median_ms": baseline["inference_latency"]["leaf_median_ms"],
            "field_median_ms": baseline["inference_latency"]["field_median_ms"],
            "model_size_pytorch_mb": baseline["model_sizes"]["pytorch_mb"],
        },
        "improvements": [],
        "regressions": [],
    }
    
    # Leaf latency
    current_leaf = current["inference_latency"]["leaf_median_ms"]
    baseline_leaf = baseline["inference_latency"]["leaf_median_ms"]
    
    if current_leaf < baseline_leaf:
        improvement = ((baseline_leaf - current_leaf) / baseline_leaf) * 100
        comparison["improvements"].append({
            "metric": "leaf_latency",
            "improvement_percent": round(improvement, 2),
            "old": baseline_leaf,
            "new": current_leaf,
        })
    elif current_leaf > baseline_leaf:
        regression = ((current_leaf - baseline_leaf) / baseline_leaf) * 100
        comparison["regressions"].append({
            "metric": "leaf_latency",
            "regression_percent": round(regression, 2),
            "old": baseline_leaf,
            "new": current_leaf,
        })
    
    # Field latency
    current_field = current["inference_latency"]["field_median_ms"]
    baseline_field = baseline["inference_latency"]["field_median_ms"]
    
    if current_field < baseline_field:
        improvement = ((baseline_field - current_field) / baseline_field) * 100
        comparison["improvements"].append({
            "metric": "field_latency",
            "improvement_percent": round(improvement, 2),
            "old": baseline_field,
            "new": current_field,
        })
    elif current_field > baseline_field:
        regression = ((current_field - baseline_field) / baseline_field) * 100
        comparison["regressions"].append({
            "metric": "field_latency",
            "regression_percent": round(regression, 2),
            "old": baseline_field,
            "new": current_field,
        })
    
    # Model size
    current_size = current["model_sizes"]["pytorch_mb"]
    baseline_size = baseline["model_sizes"]["pytorch_mb"]
    
    if current_size < baseline_size:
        improvement = ((baseline_size - current_size) / baseline_size) * 100
        comparison["improvements"].append({
            "metric": "model_size",
            "improvement_percent": round(improvement, 2),
            "old": baseline_size,
            "new": current_size,
        })
    
    # Output comparison
    save_json(args.output, comparison)
    print(f"Comparison saved to {args.output}")
    
    # Update baseline if improvements made
    if args.update_baseline and comparison["improvements"]:
        baseline.update(current)
        baseline["updated_at"] = datetime.now().isoformat()
        save_json(baseline_benchmark, baseline)
        print("Baseline updated with improvements.")
    
    # Print summary
    print("\n=== Benchmark Comparison Summary ===")
    print(f"Leaf Latency: {current_leaf:.2f}ms (baseline: {baseline_leaf:.2f}ms)")
    print(f"Field Latency: {current_field/1000:.2f}s (baseline: {baseline_field/1000:.2f}s)")
    print(f"Model Size: {current_size:.2f}MB (baseline: {baseline_size:.2f}MB)")
    print(f"\nImprovements: {len(comparison['improvements'])}")
    print(f"Regressions: {len(comparison['regressions'])}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())