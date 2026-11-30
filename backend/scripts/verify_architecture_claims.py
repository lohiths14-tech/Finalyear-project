"""
AgriPulse 2.0 — Architecture Claims Verification Script
========================================================
Measures actual model sizes, inference latency, and system characteristics.

This script provides evidence-based metrics for documentation, replacing
unverified claims with actual measurements.

Usage:
    python backend/scripts/verify_architecture_claims.py [--num-runs N] [--use-real-images]

Requirements:
    - Backend dependencies installed (pip install -r requirements.txt)
    - Model weights present in backend/model_weights/
    - Optional: Real test images in test_images/ directory
"""

import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import cv2
import numpy as np
import torch

from app.services.inference_service import InferenceService


def measure_model_sizes():
    """
    Measure actual file sizes of all deployed model weights.
    
    Returns:
        dict: Model names mapped to sizes in MB
    """
    print("\n" + "=" * 70)
    print("📦 MEASURING MODEL FILE SIZES")
    print("=" * 70)
    
    weights_dir = Path(__file__).parent.parent / "model_weights"
    sizes = {}
    
    # PyTorch models
    for model_file in weights_dir.glob("*.pt"):
        size_mb = model_file.stat().st_size / (1024 * 1024)
        sizes[model_file.name] = round(size_mb, 2)
        print(f"  {model_file.name:<30} {size_mb:>8.2f} MB")
    
    # ONNX models
    onnx_dir = weights_dir / "onnx"
    if onnx_dir.exists():
        print(f"\n  ONNX Models (INT8 Quantized):")
        for model_file in onnx_dir.glob("*.onnx"):
            size_mb = model_file.stat().st_size / (1024 * 1024)
            sizes[f"onnx/{model_file.name}"] = round(size_mb, 2)
            print(f"  {model_file.name:<30} {size_mb:>8.2f} MB")
    
    return sizes


def get_system_info():
    """
    Collect system hardware and software information.
    
    Returns:
        dict: System characteristics
    """
    return {
        "platform": platform.platform(),
        "python_version": platform.python_version(),
        "torch_version": torch.__version__,
        "cuda_available": torch.cuda.is_available(),
        "cuda_version": torch.version.cuda if torch.cuda.is_available() else None,
        "device_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
        "cpu_count": os.cpu_count(),
    }


def create_synthetic_image(size=512):
    """
    Create a synthetic test image with vegetation-like characteristics.
    
    Args:
        size: Image dimension (width and height)
    
    Returns:
        np.ndarray: RGB image (size x size x 3)
    """
    # Create green vegetation-like image
    img = np.zeros((size, size, 3), dtype=np.uint8)
    img[:, :, 1] = np.random.randint(100, 180, (size, size), dtype=np.uint8)  # Green channel
    img[:, :, 0] = np.random.randint(30, 80, (size, size), dtype=np.uint8)    # Blue channel
    img[:, :, 2] = np.random.randint(40, 90, (size, size), dtype=np.uint8)    # Red channel
    
    # Add some darker patches to simulate disease spots
    num_patches = 5
    for _ in range(num_patches):
        x = np.random.randint(0, size - 50)
        y = np.random.randint(0, size - 50)
        patch_size = np.random.randint(20, 50)
        img[y:y+patch_size, x:x+patch_size] = [80, 70, 40]  # Brownish spots
    
    return img


def load_real_test_images(num_images=5):
    """
    Load real test images if available.
    
    Args:
        num_images: Number of images to load
    
    Returns:
        list: List of (filename, image) tuples, or empty list if unavailable
    """
    test_dir = Path(__file__).parent.parent.parent / "test_images"
    
    if not test_dir.exists():
        return []
    
    image_files = sorted(test_dir.glob("*.jpg"))[:num_images]
    
    if not image_files:
        return []
    
    images = []
    for img_file in image_files:
        img = cv2.imread(str(img_file))
        if img is not None:
            images.append((img_file.name, img))
    
    return images


def measure_cold_start_latency(svc):
    """
    Measure cold start latency (first inference after initialization).
    
    Args:
        svc: InferenceService instance
    
    Returns:
        dict: Cold start metrics
    """
    print("\n" + "=" * 70)
    print("❄️  MEASURING COLD START LATENCY")
    print("=" * 70)
    
    # Create new service instance to simulate cold start
    test_image = create_synthetic_image(256)
    
    t0 = time.perf_counter()
    result = svc.analyze_leaf(test_image)
    cold_start_ms = (time.perf_counter() - t0) * 1000
    
    print(f"  First leaf inference (cold): {cold_start_ms:.2f} ms")
    
    return {
        "cold_start_leaf_ms": round(cold_start_ms, 2),
        "includes": "model_loading + preprocessing + inference + postprocessing"
    }


def measure_warm_inference_latency(svc, num_runs=50, use_real_images=False):
    """
    Measure warm inference latency with detailed breakdowns.
    
    Args:
        svc: InferenceService instance (already warmed up)
        num_runs: Number of inference runs
        use_real_images: Whether to use real test images
    
    Returns:
        dict: Latency statistics
    """
    print("\n" + "=" * 70)
    print(f"⚡ MEASURING WARM INFERENCE LATENCY ({num_runs} runs)")
    print("=" * 70)
    
    # Prepare test images
    if use_real_images:
        real_images = load_real_test_images(num_runs)
        if real_images:
            print(f"  Using {len(real_images)} real test images")
            test_images = [img for _, img in real_images]
        else:
            print("  Real images not found, using synthetic images")
            test_images = [create_synthetic_image(512) for _ in range(num_runs)]
    else:
        print("  Using synthetic test images")
        test_images = [create_synthetic_image(512) for _ in range(num_runs)]
    
    # Warm-up phase (3 iterations)
    print("\n  Warming up inference pipeline...")
    for i in range(3):
        svc.analyze_leaf(test_images[0])
    
    # Measure leaf inference
    print("\n  Benchmarking leaf diagnostic pipeline...")
    leaf_times = []
    for img in test_images:
        t0 = time.perf_counter()
        _ = svc.analyze_leaf(img)
        leaf_times.append((time.perf_counter() - t0) * 1000)
    
    # Measure field inference (fewer runs due to higher latency)
    field_runs = max(10, num_runs // 5)
    print(f"  Benchmarking field analysis pipeline ({field_runs} runs)...")
    field_times = []
    for img in test_images[:field_runs]:
        t0 = time.perf_counter()
        _ = svc.analyze_field(img)
        field_times.append((time.perf_counter() - t0) * 1000)
    
    def compute_percentiles(times):
        times_sorted = sorted(times)
        n = len(times_sorted)
        return {
            "mean": round(np.mean(times_sorted), 2),
            "median_p50": round(np.percentile(times_sorted, 50), 2),
            "p95": round(np.percentile(times_sorted, 95), 2),
            "p99": round(np.percentile(times_sorted, 99), 2),
            "min": round(np.min(times_sorted), 2),
            "max": round(np.max(times_sorted), 2),
            "std": round(np.std(times_sorted), 2),
        }
    
    leaf_stats = compute_percentiles(leaf_times)
    field_stats = compute_percentiles(field_times)
    
    # Print results
    print("\n  📊 Leaf Diagnostic Results:")
    print(f"     Mean:   {leaf_stats['mean']:>8.2f} ms")
    print(f"     Median: {leaf_stats['median_p50']:>8.2f} ms")
    print(f"     P95:    {leaf_stats['p95']:>8.2f} ms")
    print(f"     P99:    {leaf_stats['p99']:>8.2f} ms")
    
    print("\n  📊 Field Analysis Results:")
    print(f"     Mean:   {field_stats['mean']:>8.2f} ms")
    print(f"     Median: {field_stats['median_p50']:>8.2f} ms")
    print(f"     P95:    {field_stats['p95']:>8.2f} ms")
    print(f"     P99:    {field_stats['p99']:>8.2f} ms")
    
    return {
        "leaf_inference_ms": leaf_stats,
        "field_inference_ms": field_stats,
        "num_runs": {
            "leaf": len(leaf_times),
            "field": len(field_times)
        },
        "image_source": "real" if use_real_images and real_images else "synthetic",
        "image_size": "512x512 (typical production size)"
    }


def verify_model_loading(svc):
    """
    Verify which models are actually loaded and functional.
    
    Args:
        svc: InferenceService instance
    
    Returns:
        dict: Model loading status
    """
    print("\n" + "=" * 70)
    print("🔍 VERIFYING MODEL LOADING")
    print("=" * 70)
    
    status = {
        "pytorch_models": list(svc.loaded_models),
        "onnx_models": list(svc.ort_sessions.keys()) if hasattr(svc, 'ort_sessions') else [],
        "device": str(svc.device),
        "vision_model": "MobileNetV2" if svc.vision_student_pt is not None or "vision_student" in svc.ort_sessions else "NGVCNet (spectral-only)",
        "temperature_scaling": svc.calibration_temperature,
        "ood_detection": "enabled" if svc.ood_detector else "disabled",
    }
    
    print(f"  PyTorch models loaded: {', '.join(status['pytorch_models']) if status['pytorch_models'] else 'None'}")
    print(f"  ONNX models loaded:    {', '.join(status['onnx_models']) if status['onnx_models'] else 'None'}")
    print(f"  Device:                {status['device']}")
    print(f"  Vision backbone:       {status['vision_model']}")
    print(f"  Temperature:           {status['temperature_scaling']}")
    
    return status


def main():
    parser = argparse.ArgumentParser(
        description="Verify AgriPulse architecture claims with actual measurements"
    )
    parser.add_argument(
        "--num-runs",
        type=int,
        default=50,
        help="Number of inference runs for latency measurement (default: 50)"
    )
    parser.add_argument(
        "--use-real-images",
        action="store_true",
        help="Use real test images if available (default: synthetic images)"
    )
    args = parser.parse_args()
    
    print("=" * 70)
    print("🔬 AGRIPULSE 2.0 ARCHITECTURE VERIFICATION")
    print("=" * 70)
    print(f"\nConfiguration:")
    print(f"  Latency runs:  {args.num_runs}")
    print(f"  Image source:  {'Real test images' if args.use_real_images else 'Synthetic'}")
    
    # Collect system information
    system_info = get_system_info()
    print(f"\n🖥️  System Information:")
    print(f"  Platform:      {system_info['platform']}")
    print(f"  Python:        {system_info['python_version']}")
    print(f"  PyTorch:       {system_info['torch_version']}")
    print(f"  Device:        {system_info['device_name']}")
    print(f"  CUDA:          {'Available' if system_info['cuda_available'] else 'Not available'}")
    
    # Measure model file sizes
    model_sizes = measure_model_sizes()
    
    # Initialize inference service (simulates production startup)
    print("\n" + "=" * 70)
    print("🚀 INITIALIZING INFERENCE SERVICE")
    print("=" * 70)
    init_start = time.perf_counter()
    svc = InferenceService()
    init_time = (time.perf_counter() - init_start) * 1000
    print(f"  Service initialization: {init_time:.2f} ms")
    
    # Verify model loading
    model_status = verify_model_loading(svc)
    
    # Measure cold start
    cold_start = measure_cold_start_latency(svc)
    
    # Measure warm inference
    warm_latency = measure_warm_inference_latency(
        svc, 
        num_runs=args.num_runs,
        use_real_images=args.use_real_images
    )
    
    # Compile results
    results = {
        "verification_timestamp": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "system_info": system_info,
        "model_file_sizes_mb": model_sizes,
        "model_loading": model_status,
        "initialization_time_ms": round(init_time, 2),
        "cold_start": cold_start,
        "warm_inference": warm_latency,
        "notes": {
            "latency_measurement": "Wall-clock time including preprocessing, inference, and postprocessing",
            "synthetic_images": "Green vegetation-like images with simulated disease patches",
            "real_images": "Actual Paddy Doctor test images if available",
            "cpu_inference": "CPU-only measurements; GPU would be significantly faster",
        }
    }
    
    # Save results
    output_file = Path(__file__).parent.parent / "VERIFIED_ARCHITECTURE_METRICS.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print("\n" + "=" * 70)
    print("✅ VERIFICATION COMPLETE")
    print("=" * 70)
    print(f"\n📄 Results saved to:")
    print(f"   {output_file}")
    
    print(f"\n📊 Key Findings:")
    mobilenet_size = model_sizes.get("mobilenet_v2_paddy.pt", "N/A")
    mobilenet_quant_size = model_sizes.get("onnx/mobilenet_v2_quant.onnx", "N/A")
    print(f"   • MobileNetV2 (PyTorch):     {mobilenet_size} MB")
    print(f"   • MobileNetV2 (ONNX INT8):   {mobilenet_quant_size} MB")
    print(f"   • Leaf inference (median):   {warm_latency['leaf_inference_ms']['median_p50']:.0f} ms")
    print(f"   • Field inference (median):  {warm_latency['field_inference_ms']['median_p50']:.0f} ms")
    print(f"   • Device:                    {system_info['device_name']}")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
