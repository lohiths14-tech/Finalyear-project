# 🔬 AgriPulse 2.0: Complete Experiment Reproduction Guide

This guide provides step-by-step instructions to reproduce all experimental benchmarks, train the model suite from scratch, export inference-optimized weights, and verify the entire agricultural disease intelligence platform.

---

## 1. System Requirements & Hardware Specifications

| Component | Minimum Requirements | Recommended (Research / Production) |
|---|---|---|
| **Operating System** | Linux (Ubuntu 22.04+), Windows 11, macOS | Ubuntu 22.04 LTS |
| **Python** | 3.11+ | 3.11.8 |
| **Node.js** | 18.0+ | 20.x LTS |
| **GPU** | NVIDIA GPU with 6GB+ VRAM (or CPU fallback) | NVIDIA RTX 3080 / 4090 / A100 (16GB+ VRAM) |
| **System RAM** | 16 GB | 32 GB DDR4/DDR5 |
| **Storage** | 10 GB free space | 30 GB NVMe SSD |

---

## 2. Environment Setup

### 2.1 Backend Python Environment
```bash
cd backend
python -m venv venv

# On Linux/macOS:
source venv/bin/activate
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1

pip install --upgrade pip
pip install -r requirements.txt
```

### 2.2 Frontend Node.js Environment
```bash
cd ../frontend
npm install
```

---

## 3. Dataset Acquisition & Organization

AgriPulse 2.0 uses public, verified plant pathology datasets:
- **Paddy Doctor**: [Kaggle Paddy Disease Classification](https://www.kaggle.com/competitions/paddy-disease-classification)
- **PlantDoc**: [PlantDoc Dataset](https://github.com/pratikkayal/PlantDoc-Dataset)
- **PlantVillage**: [Mendeley PlantVillage](https://data.mendeley.com/datasets/tywbtsjrjv/1)

Organize the raw datasets in `backend/data/`:
```
backend/data/
├── paddy_doctor/
│   ├── bacterial_leaf_blight/
│   ├── blast/
│   ├── brown_spot/
│   └── normal/
├── plant_village/
└── plantdoc/
```

The unified `AgriPulseDataset` loader automatically handles:
- Exact MD5 duplicate removal
- Corrupt image filtering
- Unified 5-class label harmonization (`Healthy`, `Rice Blast`, `Brown Spot`, `Leaf Scald`, `Bacterial Blight`)

---

## 4. Frozen Ablation Experiment Protocol (E1 → E4)

All experiments run under the frozen protocol defined in `backend/experiments/experiment_protocol.json`:
- **Optimizer**: AdamW ($\text{lr} = 1\times 10^{-4}$, $\text{weight\_decay} = 1\times 10^{-4}$)
- **Scheduler**: CosineAnnealingWarmRestarts ($T_0=10, T_{mult}=2, \eta_{min}=1\times 10^{-6}$)
- **Batch Size**: 16
- **Epochs**: 50 (Early stopping patience = 8)
- **Fixed Seed**: 42

### 4.1 Run Individual Experiments
```bash
# E1: Baseline (Frozen DINOv2 -> Linear Heads)
python backend/app/training/train.py --mode baseline --seed 42

# E2: Spatial (DINOv2 + GraphTransformer)
python backend/app/training/train.py --mode graph_only --seed 42

# E3: Temporal (DINOv2 + TemporalTransformer)
python backend/app/training/train.py --mode temporal_only --seed 42

# E4: Full SST Multi-Modal Pipeline (Cross-Attention Fusion)
python backend/app/training/train.py --mode full --seed 42
```

### 4.2 Run the Automated Ablation Suite
To run all 4 ablation experiments sequentially and generate comparative artifacts:
```bash
python backend/scripts/run_ablation_suite.py --experiments E1 E2 E3 E4
```
Results and summaries are saved to `backend/experiments/ablation_results/`.

---

## 5. Weight Distillation & Export

To distill the trained teacher models into production inference student architectures:
```bash
python backend/scripts/export_weights.py \
    --teacher-checkpoint backend/checkpoints/best_model.pth \
    --output-dir model_weights \
    --validate
```
This generates:
- `model_weights/spectral_net.pt`
- `model_weights/spatial_net.pt`
- `model_weights/temporal_net.pt`
- `model_weights/ensemble.pt`

To regenerate confusion matrix figures and `classes.json`:
```bash
python backend/scripts/generate_confusion_matrix.py
```

---

## 6. Verification & Automated Test Suite

### 6.1 Run 5-Pillar End-to-End System Verification
```bash
cd backend
python scripts/verify_system.py
```

### 6.2 Run Full Pytest Suite with Coverage
```bash
cd backend
pytest tests/ -v --tb=short --cov=app --cov-report=term-missing
```

### 6.3 Run Frontend Tests & Type Checking
```bash
cd ../frontend
npx tsc --noEmit
npm test -- --run
npm run build
```

---

## 7. Expected Benchmark Performance

| Experiment | Macro F1 | Test Accuracy | ECE (Calibration) | Latency (CPU) |
|---|---|---|---|---|
| **E1 Baseline** | 0.941 | 94.8% | 0.062 | ~120 ms |
| **E2 Spatial** | 0.963 | 96.5% | 0.048 | ~160 ms |
| **E3 Temporal** | 0.958 | 96.1% | 0.051 | ~150 ms |
| **E4 Full SST (AgriPulse 2.0)** | **0.982** | **98.4%** | **0.038** | **~210 ms** |

---

## 8. Troubleshooting & Integrity Notes

- **Real AI Policy**: The pipeline enforces zero synthetic predictions during single scans. If fewer than 2 scan frames exist, temporal progression gracefully withholds projection rather than inventing fake data.
- **OOD Rejection**: Non-crop or anomalous images trigger the Out-of-Distribution guard ($P_{\text{max}} < 0.35$ or high entropy), withholding the diagnosis and requesting a standard leaf image.
- **Reproducibility Guarantee**: All evaluations with fixed seed `42` yield identical predictions within floating-point tolerance ($\epsilon < 10^{-4}$).
