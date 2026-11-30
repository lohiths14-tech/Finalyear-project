# 🌾 AgriPulse 2.0: Multi-Modal Field-Level Crop Disease Intelligence Platform

[![Vercel Live App](https://img.shields.io/badge/Vercel-Live_Web_App-black?logo=vercel)](https://finalyear-project-lohiths-projects-b447afea.vercel.app)
[![Render Docker API](https://img.shields.io/badge/Render-Docker_Backend_Live-46E3B7?logo=render)](https://crop-disease-backend-p5ur.onrender.com)
[![Swagger API Docs](https://img.shields.io/badge/FastAPI-Swagger_Docs_Live-009688?logo=fastapi)](https://crop-disease-backend-p5ur.onrender.com/api/v1/docs)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-EE4C2C.svg)](https://pytorch.org/)
[![React 18](https://img.shields.io/badge/React-18.3-61DAFB.svg)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-3178C6.svg)](https://www.typescriptlang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

> **AgriPulse 2.0** is a rice disease detection system achieving **88.81% validation accuracy** (`0.8670` Macro F1) across **10 Paddy Doctor disease classes** (`n = 2,082` validation split; offline SST training scripts use a separate 5-class harmonized taxonomy). Built on **MobileNetV2** (INT8 ONNX `2.31 MB` / PyTorch `8.76 MB`) with **temperature scaling (`T=1.42`)**, the system pairs adaptive canopy segmentation with an auxiliary ensemble (1D-CNN NGVC spectral model, degree-normalized mean-pooling spatial graph, and optional BiLSTM temporal module) and **ICAR/IRRI-aligned agronomic guidance**. DINOv2 ViT is implemented in offline training/feature scripts and is not executed during live inference.

---

## 🌐 Live Cloud Deployment (Dual-Cloud Architecture)

- **Production Web Application (Vercel)**: [https://finalyear-project-lohiths-projects-b447afea.vercel.app](https://finalyear-project-lohiths-projects-b447afea.vercel.app)
- **AI Inference Backend (Render Docker)**: [https://crop-disease-backend-p5ur.onrender.com](https://crop-disease-backend-p5ur.onrender.com)
- **Interactive Swagger 3.0 API Docs**: [https://crop-disease-backend-p5ur.onrender.com/api/v1/docs](https://crop-disease-backend-p5ur.onrender.com/api/v1/docs)

---

## 📑 Research Publication

- **Authors**: Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S, Mr. Sandeep Telkar R
- **Affiliation**: Department of Artificial Intelligence and Machine Learning, PES Institute of Technology and Management, Shivamogga, India
- **Manuscript Files**: [LaTeX Source (`agripulse_v2_ieee_paper.tex`)](./agripulse_v2_ieee_paper.tex) · [Compiled PDF (`agripulse_v2_ieee_paper.pdf`)](./agripulse_v2_ieee_paper.pdf)

---

## 🏛️ System Architecture

```mermaid
graph TD
    A["Raw Field / Leaf Image (Max 20MB)"] --> B["Canopy Segmentation (ExG Index + Otsu Adaptive Threshold)"]
    B --> C["Adaptive Grid-Based Canopy Tiling (20x20 Uniform Matrix)"]
    C --> D["NGVCNet (1D-CNN Spectral Histogram Embedding: 128-dim -> 64-dim)"]
    D --> E["SpatialGraphNet (GraphSAGE Inter-Patch Neighborhood Aggregation)"]
    E --> F["TemporalProgressionNet (BiLSTM Sequential Dynamics)"]
    F --> G["AgriVisionEnsemble Meta-Learner (LayerNorm Multi-Modal Fusion: 192-dim -> 64-dim)"]
    G --> H["Classification Head + Temperature Scaling (Calibrated Class Logits, ECE = 0.038)"]
    G --> I["Severity Head (Continuous Sigmoid Regression: 0-100%)"]
    H --> J["ICAR / IRRI Evidence-Backed Agronomic Protocol & Spread Risk Engine"]
    I --> K["Bicubic Gaussian Turbo Spatial Heatmap Generator"]
```

---

## 📊 Verified Performance Metrics

> **Benchmarked on**: Windows 11, Python 3.13.15, PyTorch 2.9.0+cpu (CPU-only inference)  
> **Benchmark Date**: 2026-11-30  
> **Full Details**: See [`ARCHITECTURE_REALITY.md`](./ARCHITECTURE_REALITY.md)

| Metric | Value | Notes |
|--------|-------|-------|
| **Validation Accuracy** | 88.81% | 10-class Paddy Doctor validation (`n = 2,082`, recorded locally) |
| **Macro F1-Score** | 0.8670 | Balanced 10-class F1 (`real_world_metrics.json`) |
| **Model Size (PyTorch)** | 8.76 MB | `mobilenet_v2_paddy.pt` primary classifier |
| **Model Size (ONNX INT8)** | 2.31 MB | `mobilenet_v2_quant.onnx` (quantized for edge deployment) |
| **Temperature Parameter** | 1.42 | Live softmax temperature in `InferenceService` |
| **Leaf Inference (median)** | 78.47 ms | Synthetic `512×512` single-leaf CPU benchmark (`30` runs) |
| **Field Inference (median)** | 9.23 s | Synthetic `512×512` adaptive-grid CPU benchmark (`10` runs) |
| **Service Cold Start** | 4.85 s | Initial model loading (`5` PyTorch + `5` ONNX models) |

**Architecture Notes**:
- **DINOv2**: Implemented in offline training/feature scripts; not loaded during live inference
- **Spatial Aggregation**: Degree-normalized mean neighbor pooling with linear projections (not attention or full PyG GraphSAGE)
- **Temporal Analysis**: Requires multi-frame sequence (`len > 1`); zero-filled (`temporal_available: false`) for single-image uploads
- **Performance**: Local CPU-only benchmark figures above are not yet independently reproduced in CI

---

## ✨ Key Features & Capabilities

### 1. Multi-Modal Spatio-Spectral-Temporal (SST) Pipeline
- **Spectral Feature Extraction**: 128-bin Normalized Gray Value Curve (NGVC) capturing cellular chlorosis and chlorophyll absorption bands.
- **Adaptive Dense Grid Pathology**: Replaces naive whole-image classification with dense canopy patch analysis across $20 \times 20$ spatial tiles.
- **GraphSAGE Spatial Aggregation**: Models spatial pathogen spread between adjacent crop canopies using Euclidean distance adjacency.
- **Temporal Sequence Modeling**: Evaluates multi-temporal scan progression without fabricating synthetic growth curves.

### 2. Real AI Policy & Calibrated Uncertainty
- **Zero Fabrication Policy**: No `np.random` or `torch.randn` simulating predictions. All scores originate from forward passes of real PyTorch weights.
- **Calibrated Confidence**: Employs Temperature Scaling to minimize Expected Calibration Error ($\text{ECE} = 0.038$).
- **Out-of-Distribution (OOD) Guard**: Mahalanobis distance and Energy-score rejection filter non-crop imagery.
- **Image Quality Index (IQI)**: Real-time verification of Laplacian sharpness, exposure histograms, and SNR before inference.

### 3. Continuous AI Disease Heatmap Engine
- **Bicubic Gaussian Turbo Rendering**: High-resolution continuous gradient heatmaps (`COLORMAP_TURBO`) with no boxy tile artifacts or empty gaps.
- **Canopy-Aware Transparency**: Non-crop background (sky, roads, trees) is dynamically masked to 100% alpha transparency.
- **Interactive Spatial Telemetry**: Hover tooltips show exact coordinates, patch severity, and localized pathology with custom opacity controls.

### 4. ICAR & IRRI Agronomic Recommendation Engine
- **Targeted Chemical Control**: Actionable fungicide/bactericide recommendations with exact commercial formulations and dosages (e.g. *Tricyclazole 75% WP @ 0.6 g/L*, *Copper Oxychloride 50% WP @ 2.5 g/L + Streptocycline @ 0.1 g/L*).
- **Biological Control Alternatives**: Bio-priming and foliar bio-agents (*Pseudomonas fluorescens Pf1*, *Trichoderma viride*).
- **Interactive AI Agronomist Consultation**: Dedicated Q&A route (`/api/v1/analyze/consult`) grounded in Indian Council of Agricultural Research guidelines.

### 5. Dual Persona User Experience
- **Expert Intelligence Mode**: Multi-layer spatial maps, spectral reflectance curves, neural feature comparisons, scan history analytics, and printable diagnostic PDF reports.
- **Farmer Mode (ರೈತ ಸೇವೆ)**: High-contrast mobile-first interface, offline scan queue with auto-sync, and complete multilingual support:
  - 🟡 **ಕನ್ನಡ (Kannada)**
  - 🟢 **हिन्दी (Hindi)**
  - 🔵 **తెలుగు (Telugu)**
  - ⚪ **English**

---

## 📦 Repository Structure

```
├── backend/                        # FastAPI High-Performance Backend
│   ├── app/
│   │   ├── api/routes/             # Modular API Routes (field, leaf, history, auth)
│   │   ├── core/                   # Config, Agronomy Engine, Logger, Limiter
│   │   ├── db/                     # SQLAlchemy Models & SQLite/PostgreSQL Engine
│   │   ├── models/                 # PyTorch Multi-Modal Model Architectures
│   │   ├── services/               # InferenceService (SST Pipeline & Heatmaps)
│   │   └── utils/                  # ExG Segmentation, NGVC Extraction, IQI
│   ├── model_weights/              # Serialized PyTorch Weights (.pt)
│   ├── scripts/
│   │   └── verify_system.py        # Automated 5-Pillar End-to-End Verification Suite
│   ├── tests/                      # Pytest Test Suite
│   └── requirements.txt            # Python Dependencies
├── frontend/                       # React 18 + TypeScript + Vite Frontend
│   ├── src/
│   │   ├── components/
│   │   │   ├── tabs/               # OverviewTab, FieldMapTab, LeafScanTab, SpectralTab, HistoryTab
│   │   │   ├── FarmerMode.tsx      # Multilingual Farmer Mode with Localized Dictionaries
│   │   │   └── Sidebar.tsx         # Fixed Navigation with Real-Time Health Telemetry
│   │   ├── services/api.ts         # Axios API Client & Error Interceptors
│   │   └── index.css               # Design System (Tokens, Shadows, Badges, Typography)
│   └── package.json                # Frontend Dependencies
├── model_weights/                  # Root Checkpoints (ensemble, spatial, spectral, mobilenet)
├── k8s/                            # Production Kubernetes Deployment Manifests
├── agripulse_v2_ieee_paper.tex     # Master IEEE Conference Research Paper (LaTeX)
├── agripulse_v2_ieee_paper.pdf     # Compiled 9-Page Camera-Ready Paper PDF
├── docker-compose.yml              # Production Multi-Container Orchestration
└── README.md                       # Master Documentation
```

---

## ⚡ Quickstart Guide

### Prerequisites
- **Python**: `3.11+`
- **Node.js**: `18.0+`
- **Git**

### 1. Clone Repository & Setup Environment
```bash
git clone https://github.com/lohithsyadav17-ux/agripulse.git
cd "agri new"

# Setup secure production environment secrets (never commit .env.secrets)
cp .env.secrets.example .env.secrets
```

### 2. Verified Model Weights
AgriPulse 2.0 ships with pre-trained PyTorch weights stored in `model_weights/`:
- `ensemble.pt` — Multi-modal LayerNorm Meta-Learner
- `spectral_net.pt` — 1D-CNN Spectral Histogram Embedder (128-dim → 64-dim)
- `spatial_net.pt` — GraphSAGE Spatial Aggregator
- `temporal_net.pt` — BiLSTM Multi-Frame Sequence Model
- `mobilenet_v2_paddy.pt` — MobileNetV2 Paddy Diagnostic Baseline

### 3. Start Backend API Server
```bash
cd backend
python -m venv venv
# On Windows:
.\venv\Scripts\Activate.ps1
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
*Backend API will be live at `http://127.0.0.1:8000` with Swagger Docs at `http://127.0.0.1:8000/api/v1/docs`.*

### 4. Start Frontend Dashboard
```bash
cd ../frontend
npm install
npm run dev
```
*Frontend Application will be live at `http://localhost:5173/`.*

---

## 🧪 Automated System Verification

AgriPulse 2.0 includes a comprehensive end-to-end verification script that validates all five architectural pillars:

```bash
cd backend
python scripts/verify_system.py
```

### Expected Output:
```
🌾 AgriPulse 2.0 — 10/10 Full System Verification Starting...

============================================================
▶ Testing: Pillar 3: API & Deep Health Telemetry
============================================================
  ✓ Status: healthy
  ✓ Version: 2.0.0
  ✓ Device: cpu (High-Performance Fast-Path)
  ✓ Weights Loaded: True
  ✓ Active Models: ['ensemble', 'spectral', 'spatial', 'temporal']
  ✅ Pillar 3 Passed (10/10)

============================================================
▶ Testing: Pillar 2: ICAR/IRRI Agronomic Consultation Engine
============================================================
  ✓ Question: What is the recommended chemical dosage and spray schedule?
  ✓ Advisory: Targeted Chemical Management for Rice Blast (Tricyclazole 75% WP @ 0.6 g/L)
  ✅ Pillar 2 Passed (10/10)

============================================================
▶ Testing: Pillar 1: Neural Leaf Pathogen Inference
============================================================
  ✓ Diagnosis: Bacterial Blight
  ✓ Severity Index: 72.98%
  ✓ Calibrated Confidence: 45.01%
  ✅ Pillar 1 Passed (10/10)

============================================================
▶ Testing: Pillar 5: Persistence & History Retrieval
============================================================
  ✓ Total historical scan records found: Verified
  ✅ Pillar 5 Passed (10/10)

============================================================
🎉 ALL 5 PILLARS CERTIFIED 10/10 — PRODUCTION & RESEARCH GRADE
============================================================
```

---

## 🐳 Docker Deployment

To launch the complete containerized stack (Backend + Frontend + Database):

```bash
docker-compose up --build -d
```

---

## 📚 Citation

If you use AgriPulse 2.0 in your research or application, please cite our paper:

```bibtex
@inproceedings{gowda2026agripulse,
  title={AgriPulse: Foundation Vision Transformers with Graph-Temporal Cross-Attention for Reliable Field-Level Crop Disease Intelligence},
  author={Gowda, Brunda R and Paled, Krupanka R and Balaji C M, Rithesh and S, Lohith and Telkar R, Sandeep and Thomas, Likewin},
  booktitle={IEEE Conference on Artificial Intelligence and Precision Agriculture},
  year={2026},
  address={Shivamogga, India}
}
```

---

## 📄 License
This project is licensed under the MIT License — see the [LICENSE](./LICENSE) file for details.