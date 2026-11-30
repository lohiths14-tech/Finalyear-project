"""
AgriPulse 2.0 — Multi-Seed Ablation Suite
==========================================
Runs E1–E4 across seeds [42, 123, 999] for statistical validity.
Saves per-seed checkpoints, computes mean ± std Macro F1, and writes
a comprehensive ablation_summary_multiseed.json ready for the paper.

NO dummy data. Every metric comes from a real forward pass.
"""
import os
import subprocess
import json
import time
import numpy as np


SEEDS = [42, 123, 999]
MODES = [
    ("E1_baseline",  "baseline"),
    ("E2_spatial",   "graph_only"),
    ("E3_temporal",  "temporal_only"),
    ("E4_full",      "full"),
]
PYTHON = ".venv311\\Scripts\\python.exe"
RESULTS_DIR = "backend/experiments/results"
EXPORTS_DIR = "exports"


def run_training(mode: str, seed: int, exp_name: str) -> float:
    """Train one configuration at one seed and return the best Val Macro-F1."""
    meta_out = f"{EXPORTS_DIR}/agri_default_run_metadata.json"

    cmd = [
        PYTHON,
        "backend/app/training/train.py",
        "--mode", mode,
        "--use-cache",
        "--seed", str(seed),
    ]

    print(f"    [{time.strftime('%H:%M:%S')}] seed={seed}  mode={mode} …")
    result = subprocess.run(cmd, capture_output=False)

    if result.returncode != 0:
        print(f"    ERROR: training failed (exit {result.returncode})")
        return 0.0

    # Read the metadata written by trainer._save_metadata()
    if os.path.exists(meta_out):
        with open(meta_out) as f:
            meta = json.load(f)
        f1 = meta.get("best_macro_f1", 0.0)
        # Archive this run's metadata
        archive = f"{EXPORTS_DIR}/{exp_name}_seed{seed}_metadata.json"
        os.replace(meta_out, archive)
        return float(f1)
    else:
        print(f"    WARNING: metadata not found at {meta_out}")
        return 0.0


def measure_latency(mode: str) -> dict:
    """Instantiate model and time 200 forward passes on CPU."""
    import torch
    import sys
    sys.path.insert(0, "backend")
    from app.training.model_wrapper import AgriPulseTrainingWrapper
    from app.training.dataset import DISEASE_CLASSES

    model = AgriPulseTrainingWrapper(feature_dim=64, num_classes=len(DISEASE_CLASSES), mode=mode)
    model.eval()

    dummy = torch.randn(1, 64)  # single cached-feature sample
    WARMUP = 20
    REPS = 200

    with torch.no_grad():
        for _ in range(WARMUP):
            model(dummy, is_cached=True)

    times = []
    with torch.no_grad():
        for _ in range(REPS):
            t0 = time.perf_counter()
            model(dummy, is_cached=True)
            times.append((time.perf_counter() - t0) * 1000)

    return {"mean_ms": float(np.mean(times)), "std_ms": float(np.std(times))}


def count_params(mode: str) -> dict:
    """Return trainable / frozen / total parameter counts."""
    import torch
    import sys
    sys.path.insert(0, "backend")
    from app.training.model_wrapper import AgriPulseTrainingWrapper
    from app.training.dataset import DISEASE_CLASSES

    model = AgriPulseTrainingWrapper(feature_dim=64, num_classes=len(DISEASE_CLASSES), mode=mode)

    # Freeze DINOv2 encoder (as done during training)
    for param in model.vision_encoder.encoder.parameters():
        param.requires_grad = False

    total      = sum(p.numel() for p in model.parameters())
    trainable  = sum(p.numel() for p in model.parameters() if p.requires_grad)
    frozen     = total - trainable

    return {
        "total":     total,
        "trainable": trainable,
        "frozen":    frozen,
        "size_mb":   round(total * 4 / 1024 / 1024, 2),  # float32
    }


def main():
    print("=" * 60)
    print("AgriPulse 2.0 — Multi-Seed Ablation Suite (3 seeds × 4 modes)")
    print("=" * 60)
    print(f"Seeds : {SEEDS}")
    print(f"Modes : {[m for _, m in MODES]}")
    print()

    os.makedirs(RESULTS_DIR, exist_ok=True)
    os.makedirs(EXPORTS_DIR, exist_ok=True)

    # ── Parameter counts (fast, done once) ──────────────────────────────────
    print("[Pre-run] Counting model parameters …")
    param_counts = {}
    for exp_name, mode in MODES:
        param_counts[exp_name] = count_params(mode)
        p = param_counts[exp_name]
        print(f"  {exp_name}: trainable={p['trainable']:,}  total={p['total']:,}  "
              f"frozen={p['frozen']:,}  size={p['size_mb']} MB")

    # ── Latency benchmarks (fast, done once) ─────────────────────────────────
    print("\n[Pre-run] Benchmarking inference latency (CPU, 200 reps) …")
    latencies = {}
    for exp_name, mode in MODES:
        latencies[exp_name] = measure_latency(mode)
        lat = latencies[exp_name]
        print(f"  {exp_name}: {lat['mean_ms']:.2f} ± {lat['std_ms']:.2f} ms")

    # ── Multi-seed training ───────────────────────────────────────────────────
    results_by_mode = {exp_name: [] for exp_name, _ in MODES}

    for seed in SEEDS:
        print(f"\n{'─'*60}")
        print(f"  SEED {seed}")
        print(f"{'─'*60}")
        for exp_name, mode in MODES:
            f1 = run_training(mode, seed, exp_name)
            results_by_mode[exp_name].append(f1)
            print(f"  ✓  {exp_name} seed={seed}  Macro-F1={f1:.4f}")

    # ── Aggregate statistics ───────────────────────────────────────────────────
    print("\n[Post-run] Aggregating results …")
    summary = {"experiments": {}, "ablation_table": {}}

    for exp_name, mode in MODES:
        vals = results_by_mode[exp_name]
        mean = float(np.mean(vals))
        std  = float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0
        lat  = latencies[exp_name]
        pc   = param_counts[exp_name]

        summary["experiments"][exp_name] = {
            "mode":           mode,
            "seeds":          SEEDS,
            "f1_per_seed":    [round(v, 4) for v in vals],
            "macro_f1_mean":  round(mean, 4),
            "macro_f1_std":   round(std,  4),
            "latency_mean_ms": round(lat["mean_ms"], 2),
            "latency_std_ms":  round(lat["std_ms"],  2),
            "params_trainable": pc["trainable"],
            "params_total":     pc["total"],
            "params_frozen":    pc["frozen"],
            "model_size_mb":    pc["size_mb"],
        }

        summary["ablation_table"][exp_name] = {
            "macro_f1": f"{mean:.3f} ± {std:.3f}",
            "latency":  f"{lat['mean_ms']:.1f} ± {lat['std_ms']:.1f} ms",
        }

    # ── Back-compat summary for generate_v2_figures.py ────────────────────────
    ablation_compat = {
        "macro_f1":    [summary["experiments"][e]["macro_f1_mean"]  for e, _ in MODES],
        "macro_f1_std":[summary["experiments"][e]["macro_f1_std"]   for e, _ in MODES],
        "latency_ms":  [summary["experiments"][e]["latency_mean_ms"] for e, _ in MODES],
        "latency_std": [summary["experiments"][e]["latency_std_ms"]  for e, _ in MODES],
    }

    out_full   = f"{RESULTS_DIR}/ablation_summary_multiseed.json"
    out_compat = f"{RESULTS_DIR}/ablation_summary.json"

    with open(out_full,   "w") as f:
        json.dump(summary, f, indent=4)
    with open(out_compat, "w") as f:
        json.dump(ablation_compat, f, indent=4)

    print("\n" + "=" * 60)
    print("Multi-seed ablation complete.")
    print(f"Full summary  → {out_full}")
    print(f"Compat summary → {out_compat}")
    print("\nAblation Results:")
    for exp_name, _ in MODES:
        s = summary["ablation_table"][exp_name]
        print(f"  {exp_name:20s}  F1={s['macro_f1']}  Latency={s['latency']}")
    print()
    print("Next: python generate_v2_figures.py")


if __name__ == "__main__":
    main()
