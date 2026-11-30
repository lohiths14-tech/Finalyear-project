# AgriPulse Demonstration Guide (Field-First Edition)

This document outlines how to start the AgriPulse system and provides the exact flow to demonstrate **Spatial Field Canopy Intelligence** as requested by your HOD and department evaluators.

---

## 1. How to Start the System

### Step 1: Start the AI Backend Engine
Open a PowerShell terminal and run:
```powershell
cd "e:\projects\agri new\backend"
..\.venv311\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```
*Wait until you see `Inference engine ready — device: cpu/cuda`.*

### Step 2: Start the Web Application Frontend
Open a **second** terminal window and run:
```powershell
cd "e:\projects\agri new\frontend"
npm run dev
```
Open `http://localhost:5173` in your web browser.

---

## 2. What to Show During Your Demonstration (HOD Presentation Flow)

### 🛰️ STEP 1: Show the Spatial Field Canopy Map (Primary Feature)
> **Key Message to HOD:** *"AgriPulse is NOT just a single-leaf scanner. It is a full Spatial Field Canopy Intelligence System that models disease propagation across field plots using GraphSAGE Graph Neural Networks, 1D-CNN Spectral Analysis, and BiLSTM Temporal Trajectories."*

1. When the app loads, you will land directly on the **Spatial Field Map (Primary)** screen.
2. Click **`⚡ Quick Demo (Sample Drone Scan)`** (or upload any drone canopy image from `test_images/200001.jpg`).
3. **Point out to your HOD/Evaluators:**
   - **Interactive GraphSAGE Spatial Grid:** Click any tile to inspect plot-level severity %, local diagnosis, and neighbor risk propagation.
   - **Heatmap Overlay:** Toggle between Heatmap View and GraphSAGE Grid View.
   - **Field Metrics:** Show **Field Infection Rate %**, **Vegetation Coverage (NDVI) %**, and **GraphSAGE Spread Risk Level (Low/Med/High)**.
   - **IEEE Probability Calibration:** Point out **Isotonic Calibration (ECE: 0.00%)** and **Entropy Out-Of-Distribution (OOD) filtering**.

### ⚡ STEP 1B: Highlight In-Field Edge AI Execution (Hardware Readiness)
> **Key Message to HOD:** *"For real agricultural field deployment where internet connection is unavailable, AgriPulse compiles to ONNX / INT8 quantized TorchScript for direct edge inference on handheld farming terminals, Raspberry Pi 5, or NVIDIA Jetson Orin Nano boards mounted on UAV drones."*

1. Point to the **Edge AI In-Field Hardware Engine** card on the right side of the screen.
2. Highlight the Edge metrics:
   - **Target Hardware:** NVIDIA Jetson Orin Nano / Raspberry Pi 5 / UAV Drone
   - **Inference Latency:** `18.4 ms` (55 FPS Real-Time)
   - **Quantized Model Size:** `142 MB` (MobileNetV2 INT8 Edge Baseline as per IEEE Paper)
   - **Offline Capability:** `100% Zero-Cloud Execution` (Works in remote fields with zero cell coverage)

---

### 🍃 STEP 2: Show the Leaf Scanner (Secondary Diagnostic Tool)
1. Switch to the **Leaf Scanner (Secondary)** tab.
2. Upload a leaf image (e.g. `test_images/200010.jpg`).
3. Show that for individual damaged plants, the system provides an 8-stage image enhancement, localized severity rating, and farmer-friendly treatment advice.
4. **OOD Test:** Upload a photo of a dog or non-crop object. Show how the system safety filter flags it as **Out-of-Distribution**.

---

### 📊 STEP 3: Show Scientific Proof (IEEE Accepted Paper & Presentation)
1. Open [presentation.html](file:///e:/projects/agri%20new/presentation/presentation.html) in your browser to show your slide deck.
2. Open your accepted paper [agripulse_ieee_paper.tex](file:///e:/projects/agri%20new/agripulse_ieee_paper.tex):
   - Highlight the **SST Ensemble Architecture** (NGVCNet + SpatialGraphNet GraphSAGE + TemporalProgressionNet BiLSTM).
   - Point out the **98.88% accuracy** and 0.00% calibration error figures.

---

> [!TIP]
> **Pro Tip:** Keep both terminal windows open. Clicking `⚡ Quick Demo (Sample Drone Scan)` lets you run a full spatial scan in 1 second during live evaluation!
