# PAUL 2026 - CMT Submission Kit & Metadata

**Conference:** 9th International Conference on Pattern Analysis, Understanding and Learning (PAUL 2026)  
**Submission Portal:** [https://cmt3.research.microsoft.com/PAUL2026](https://cmt3.research.microsoft.com/PAUL2026)  
**Proceedings:** Springer CCIS (*Communications in Computer and Information Science*)  
**Submission File:** [agripulse_v2_springer_ccis.pdf](file:///e:/projects/agri%20new/agripulse_v2_springer_ccis.pdf)  
**LaTeX Source:** [agripulse_v2_springer_ccis.tex](file:///e:/projects/agri%20new/agripulse_v2_springer_ccis.tex)  

---

## 1. Paper Metadata

### **Title**
```text
AgriPulse 2.0: Foundation Vision Transformers with Graph-Temporal Cross-Attention for Reliable Field-Level Crop Disease Intelligence
```

### **Running Title (Short Title)**
```text
AgriPulse 2.0: Foundation Vision Transformers for Crop Intelligence
```

---

## 2. Abstract (Ready for CMT Paste)

```text
Traditional crop disease classification models are predominantly designed for leaf-level analysis under laboratory conditions, resulting in severe performance degradation when deployed in unstructured agricultural environments. To bridge the gap between academic benchmarks and real-world field utility, we present AgriPulse 2.0, a comprehensive Field-Level Crop Disease Intelligence Platform that upgrades the Spatio-Spectral-Temporal Ensemble architecture of AgriPulse 1.0 with modern foundation-model representations and attention-based reasoning. AgriPulse 2.0 employs a frozen DINOv2 foundation vision encoder (ViT-B/14) coupled with adaptive grid-based dense patch analysis to extract robust spatial features from complex field scenes without requiring bounding box annotations. These dense features are processed through a Cross-Attention Spatio-Temporal Fusion network consisting of a multi-head Graph Transformer for inter-patch structural dependencies and a learnable-CLS-token Temporal Transformer for disease progression monitoring. A cross-attention mechanism dynamically fuses spatial, temporal, and optional environmental embeddings by using the visual representation as query against context key-value pairs. The architecture integrates a dual-head output for simultaneous classification and severity estimation, fortified by a multi-stage reliability pipeline comprising temperature scaling, isotonic regression calibration, hybrid out-of-distribution (OOD) detection (energy + Mahalanobis scoring), and exponential moving average stabilization. Furthermore, the system incorporates an ICAR-compliant agronomic decision engine with knapsack dosage mathematics, FRAC anti-resistance codes, and multilingual voice accessibility (Kannada, Hindi, Telugu, English). Extensive ablation studies on multi-source real-world datasets (Paddy Doctor, PlantDoc, PlantVillage) following a strict four-stage protocol (E1-E4) under frozen hyperparameters and identical seeds demonstrate the efficacy, calibration (ECE = 1.18%), and sub-millisecond reliability of the proposed architecture for precision agriculture intelligence.
```

---

## 3. Authors & Affiliations

| # | Name | Email | Institution | Country |
|---|---|---|---|---|
| 1 | Brunda R Gowda | gowdabrundar@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 2 | Krupanka R Paled | krupankarpaled17@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 3 | Rithesh Balaji C M | ritheshbalajicm350@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 4 | Lohith S | lohiths7788@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 5 | Sandeep Telkar R | sandeep.dcn@gmail.com | PES Institute of Technology and Management, Shivamogga | India |
| 6 | Likewin Thomas | likewinthomas@gmail.com | PES Institute of Technology and Management, Shivamogga | India |

---

## 4. Subject Areas / Tracks (CMT Category Selection)

Select these corresponding categories during submission in CMT:
1. **Primary Subject Area:** Pattern Recognition / Computer Vision / Deep Learning
2. **Secondary Subject Area:** Applications of AI / Machine Learning in Agriculture & Sustainable Intelligent Systems
3. **Additional Relevant Topics:**
   - Foundation & Vision Transformers (DINOv2)
   - Graph Neural Networks & Spatial Reasoning
   - Uncertainty Calibration & Out-of-Distribution (OOD) Detection
   - Explainable and Trustworthy AI

---

## 5. Keywords

```text
Foundation Vision Models, DINOv2, Precision Agriculture, Graph Transformer, Temporal Transformer, Cross-Attention Fusion, Out-of-Distribution Detection, Probability Calibration, Dense Patch Analysis, Agronomic Decision Support
```

---

## 6. Submission Checklist

- [x] Official Springer LNCS/CCIS class file (`llncs.cls`) integrated.
- [x] LaTeX source (`agripulse_v2_springer_ccis.tex`) converted to 1-column format.
- [x] All 7 figures verified and scaled without overflow.
- [x] All mathematical formulations, equations, and tables typeset cleanly.
- [x] Full bibliography with 33 standard citations formatted in Springer style.
- [x] PDF compiled cleanly: `agripulse_v2_springer_ccis.pdf` (17 pages, 0 errors, 0 float warnings).
- [ ] Submit PDF on Microsoft CMT before **August 20, 2026** (Round 1) or **September 3, 2026** (Round 2).
