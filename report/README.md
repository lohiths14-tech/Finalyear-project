# AgriPulse 2.0 — Technical Project Report

This directory contains the complete, publication-grade LaTeX project report for **AgriPulse 2.0: Multi-Modal Field-Level Crop Disease Intelligence Platform with Spatio-Temporal Foundation Transformers, Calibrated Uncertainty, and Evidence-Backed Agronomic Guidance**.

---

## 📁 Project Directory Structure

```
report/
├── main.tex                       # Master LaTeX source document
├── references.bib                 # IEEE format BibTeX bibliography
├── README.md                      # Compilation and documentation guide
├── sections/
│   ├── 01_introduction.tex        # Introduction, motivation, failure modes, contributions
│   ├── 02_system_overview.tex     # 7-stage pipeline, design principles, module table
│   ├── 03_architectures.tex       # IQI, DINOv2, Graph Transformer, Temporal Transformer, Cross-Attention
│   ├── 04_reliability.tex         # Temperature scaling, Isotonic, OOD energy/Mahalanobis, Heatmap
│   ├── 05_datasets_protocol.tex   # Paddy Doctor, PlantDoc, PlantVillage, E1-E4 frozen protocol
│   ├── 06_results.tex             # Multi-seed ablation, baseline heads, confusion matrix, ECE
│   ├── 07_dashboard.tex           # Web dashboard architecture and 6 core interface figures
│   ├── 08_agronomy.tex            # ICAR guidelines, 16L knapsack sprayer dilution math, FRAC codes
│   ├── 09_discussion.tex          # Theoretical insights, edge hardware latency, honest limitations
│   └── 10_conclusion.tex          # Final synthesis, core achievements, and future directions
├── tables/
│   ├── modules.tex                # Summary of core neural modules
│   ├── hyperparameters.tex        # Frozen hyperparameter configuration
│   ├── ablation.tex               # Multi-seed ablation study (E1-E4)
│   ├── baselines.tex              # Comparison with Linear Probe & MLP heads
│   └── calibration.tex            # ECE reduction across post-hoc calibration methods
└── figures/
    ├── fig1_v2_architecture.png   # 7-stage system architecture diagram
    ├── fig2_v2_training_curves.png # Training loss and validation F1 trajectories
    ├── fig3_v2_confusion_matrix.png# Normalized confusion matrix (5x5)
    ├── fig4_v2_calibration.png    # Reliability diagram & ECE bar chart
    ├── fig5_v2_ablation.png       # Macro F1 and inference latency comparison
    ├── fig6_v2_comparison.png     # Head architecture performance comparison
    ├── fig7_v2_ood_detection.png  # Energy & Mahalanobis OOD score distributions
    ├── dashboard_field_map.png    # Spatial Field Canopy Map (Interactive Grid + Heatmap)
    ├── dashboard_leaf_scanner.png # Micro-Level Leaf Diagnostic Scanner
    ├── dashboard_overview.png     # Command Overview & Real-Time Telemetry
    ├── dashboard_spectral.png     # Spectral Reflectance 128-Bin Curve & Latent Radar
    ├── dashboard_history.png      # Persistence & Scan Audit Trail
    └── dashboard_farmer_mode.png  # Farmer Mode (Kannada/Multilingual + Dosage Calculator)
```

---

## ⚙️ Compilation Instructions

### Prerequisites
- MiKTeX or TeX Live installed with `pdflatex` and `bibtex`.

### Build Commands (PowerShell / Command Prompt)

Run the standard 4-pass compilation sequence in the `report/` folder:

```powershell
cd "e:\projects\agri new\report"

pdflatex -interaction=nonstopmode main.tex
bibtex main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

This will produce `main.pdf` in the `report/` directory.

---

## 🖼️ Updating Dashboard Screenshots

To replace any dashboard figure with a fresh screenshot captured from the live web application (`http://localhost:5173`):
1. Save your screenshot in PNG format.
2. Place the file inside `report/figures/` using the appropriate filename:
   - `dashboard_field_map.png`
   - `dashboard_leaf_scanner.png`
   - `dashboard_overview.png`
   - `dashboard_spectral.png`
   - `dashboard_history.png`
   - `dashboard_farmer_mode.png`
3. Re-run `pdflatex main.tex` to instantly update the PDF.
