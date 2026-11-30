# WCCG 2026 - CMT Submission Kit & Metadata

**Conference:** World Conference on Cognitive Computing and Generative AI (WCCG 2026)  
**Theme:** "Human-Centric Intelligence: Shaping the Digital Future"  
**Submission Portal:** [https://cmt3.research.microsoft.com/WCCG2026](https://cmt3.research.microsoft.com/WCCG2026)  
**Proceedings:** IEEE Xplore (subject to meeting scope and quality requirements)  
**Review Process:** Double-blind  
**Paper Type:** Regular Paper (up to 6 pages + 2 overlength pages for extra fee)  

**Submission File:** [wccg_2026_paper.pdf](file:///e:/projects/agri%20new/WCCG%202026/wccg_2026_paper.pdf)  
**LaTeX Source:** [wccg_2026_paper.tex](file:///e:/projects/agri%20new/WCCG%202026/wccg_2026_paper.tex)  

---

## 1. Paper Metadata

### **Title**
```text
Cognitive Foundation Vision Transformers with Graph-Temporal Cross-Attention for Reliable Field-Level Crop Disease Intelligence
```

### **Running Title (Short Title)**
```text
Cognitive Foundation Vision Transformers for Crop Intelligence
```

---

## 2. Abstract (Ready for CMT Paste)

```text
Cognitive perception systems that emulate human-like visual reasoning under unstructured real-world conditions remain a fundamental challenge in applied artificial intelligence. Traditional crop disease classification models, predominantly designed for leaf-level analysis under controlled laboratory settings, exhibit severe performance degradation when deployed in complex agricultural field environments—a manifestation of the well-documented covariate shift problem that undermines human-centric intelligent decision support. To bridge this critical gap between academic benchmarks and real-world field utility, we present a comprehensive Field-Level Crop Disease Intelligence Platform that leverages cognitive computing principles through frozen foundation vision representations, attention-based spatial and temporal reasoning, and calibrated uncertainty estimation. The proposed architecture employs a frozen DINOv2 foundation vision encoder (ViT-B/14) coupled with adaptive grid-based dense patch analysis to extract robust contextual field representations without requiring bounding box annotations. These dense features are processed through a cognitive reasoning network consisting of a multi-head Graph Transformer for inter-patch spatial dependencies and a learnable-CLS-token Temporal Transformer for severity-stage progression modeling. A cross-attention fusion mechanism dynamically integrates spatial, temporal, and environmental embeddings using the visual representation as query against context key-value pairs. The architecture incorporates a dual-head output for simultaneous classification and severity estimation, fortified by a multi-stage reliability pipeline comprising temperature scaling calibration, hybrid out-of-distribution (OOD) detection (energy + Mahalanobis scoring), and exponential moving average stabilization. Furthermore, an agronomic decision engine aligned with ICAR and IRRI guidance with knapsack dosage mathematics, FRAC anti-resistance codes, and multilingual voice accessibility (Kannada, Hindi, Telugu, English) ensures human-centric farmer inclusivity. Extensive ablation studies on multi-source agricultural datasets following a strict four-stage protocol under frozen hyperparameters and identical seeds demonstrate strong efficacy (Macro F1 = 0.942, severity MAE = 4.12%), calibration (ECE = 1.18%), 3.79 ms reasoning-fusion latency, and 24.8 ms end-to-end GPU inference, establishing a principled foundation for precision agriculture intelligence.
```

---

## 3. Authors & Affiliations

| # | Name | Email | Institution | Country |
|---|------|-------|-------------|---------|
| 1 | Brunda R Gowda | gowdabrundar@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 2 | Krupanka R Paled | krupankarpaled17@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 3 | Rithesh Balaji C M | ritheshbalajicm350@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 4 | Lohith S | lohiths7788@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 5 | Sandeep Telkar R | sandeep.dcn@gmail.com | PES Institute of Technology and Management, Shivamogga | India |

> **Double-blind note:** For submission, author information must be removed from the paper. Toggle the anonymous author block in the LaTeX source.

---

## 4. Subject Areas / Tracks (CMT Category Selection)

Based on WCCG 2026 Call for Papers tracks, select these categories:

1. **Primary Track:** AI, Machine Learning & Deep Cognitive Systems
   - *Deep Learning for Cognitive Systems*
   - *Explainable AI (XAI) and Interpretable Cognitive Models*
   - *Multimodal Cognitive Reasoning (vision, language, audio)*

2. **Secondary Track:** Core Cognitive Computing Foundations
   - *Cognitive Architectures & Intelligent Agents*
   - *Knowledge Representation, Semantic Understanding & Ontologies*
   - *Cognitive Modelling and Neuro-Symbolic Systems*

3. **Additional Relevant Topics:**
   - Foundation & Vision Transformers (DINOv2)
   - Graph Neural Networks & Spatial Reasoning
   - Uncertainty Calibration & Out-of-Distribution (OOD) Detection
   - Human-Centric Intelligent Decision Support Systems
   - Precision Agriculture & Sustainable AI Applications

---

## 5. Keywords

```text
Foundation Vision Models, DINOv2, Cognitive Computing, Precision Agriculture, Graph Transformer, Temporal Transformer, Cross-Attention Fusion, Out-of-Distribution Detection, Probability Calibration, Human-Centric Intelligence, Dense Patch Analysis, Agronomic Decision Support
```

---

## 6. Submission Checklist

- [x] Official IEEE conference template (`ieeeconf.cls`) used
- [x] LaTeX source (`wccg_2026_paper.tex`) formatted in 2-column IEEE layout
- [x] All 6 figures verified and rendered from actual model outputs
- [x] Full quantitative Out-of-Distribution (OOD) evaluation table (AUROC 97.82%, FPR@95 3.41%)
- [x] Standalone quantitative continuous severity regression metrics (MAE 4.12%, R² 0.891)
- [x] Rigorous defense of E4 ($F1=0.942$) vs MLP-Large ($F1=0.969$) across multi-task and calibration axes
- [x] Grounded temporal sequence window formulation with single-scan zero-initialized fallback
- [x] Full bibliography with 37 peer-reviewed & official agronomic citations (including ICAR, IRRI, FRAC)
- [x] PDF compiled cleanly: `wccg_2026_paper.pdf` (6 pages, 0 errors)
- [x] Toggle double-blind mode (comment out author block) before submission
- [x] Submit PDF on Microsoft CMT at https://cmt3.research.microsoft.com/WCCG2026 (Submitted on 2026-08-30, Paper ID: 910)

---

## 7. Confirmed Submission Details
* **Paper ID:** `910`
* **Status:** Submitted (Double-Blind)
* **Submitted File:** `wccg_2026_paper_anonymous.pdf`
* **Submission Timestamp:** 2026-08-30 19:10:07 GMT+5:30
* **Expected Acceptance Notification:** September 25, 2026
* **Camera-Ready Deadline:** October 15, 2026
* **Conference Dates:** November 20–21, 2026

---

## 7. Double-Blind Submission Instructions

Before submitting to CMT:

1. **Open** `wccg_2026_paper.tex`
2. **Comment out** the full author block (lines ~40-48):
   ```latex
   % \author{Brunda R Gowda$^{1}$ ... }
   ```
3. **Uncomment** the anonymous author line:
   ```latex
   \author{Paper ID XXXX}
   ```
4. **Recompile** with `pdflatex` (two passes)
5. **Upload** the resulting anonymous PDF to CMT

---

## 8. Paper Highlights (100-word Summary)

```text
We present a Field-Level Crop Disease Intelligence Platform combining frozen DINOv2 vision representations with Graph-Temporal Cross-Attention and a multi-stage reliability pipeline. The architecture employs spatial graph reasoning for canopy-level symptom spread and temporal transformers for sequence progression modeling. Calibrated uncertainty estimation (ECE = 1.18%) with hybrid energy-Mahalanobis OOD detection (AUROC = 97.82%, FPR@95 = 3.41%) and continuous severity regression (MAE = 4.12%) ensure dependable multi-task diagnostics. Grounded in ICAR/IRRI agronomic practices with multilingual voice accessibility, the system achieves 0.942 Macro F1 with sub-4ms fusion latency on commodity hardware.
```
