# FORM 2 - PATENT SPECIFICATION (PROVISIONAL / COMPLETE)
### THE PATENTS ACT, 1970 (39 OF 1970) & THE PATENT RULES, 2003

---

## 1. TITLE OF THE INVENTION
**SPATIO-SPECTRAL-TEMPORAL (SST) MULTIMODAL AI FUSION FRAMEWORK WITH OUT-OF-DISTRIBUTION CALIBRATION FOR PRECISION CROP DIAGNOSTICS**

---

## 2. APPLICANT(S) / INVENTORS
1. **Brunda R Gowda** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)
2. **Krupanka R Paled** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)
3. **Rithesh Balaji C M** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)
4. **Lohith S** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)
5. **Sandeep Telkar R** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)
6. **Likewin Thomas** (Department of AI & ML, PESITM Shivamogga, Karnataka, India)

---

## 3. FIELD OF THE INVENTION
This invention relates to artificial intelligence systems for precision agriculture. More particularly, the present invention relates to a multimodal deep learning pipeline that combines spatial graph neural networks, spectral vegetation index features, and temporal disease progression models with a post-inference probability calibration and out-of-distribution (OOD) detection layer for reliable crop disease detection and severity estimation.

---

## 4. BACKGROUND & OBJECTIVE OF THE INVENTION
Existing deep learning crop disease classifiers (such as single-image CNNs) achieve high laboratory accuracy (e.g., >99% on PlantVillage dataset) but suffer severe performance degradation (dropping below 50% accuracy) under real field conditions. This collapse is driven by three key factors:
1. **Spatial Blindness:** Standard classifiers ignore spatial context and neighboring plot infection dynamics.
2. **Temporal Isolation:** Single-frame images fail to capture the rate of disease progression over time.
3. **Overconfidence & Miscalibration:** Deep models output artificially high confidence scores even on noisy, blurry, or non-crop (OOD) images.

**Objective:** The primary objective of the present invention is to provide a multi-stream fusion architecture (SST) combined with an automated reliability layer that eliminates overconfident misclassifications and provides calibrated, field-robust disease diagnostics and severity estimates.

---

## 5. SUMMARY OF THE INVENTION
The present invention discloses a Spatio-Spectral-Temporal (SST) fusion architecture comprising:
1. **NGVCNet (Spectral Sub-network):** A 1D Convolutional Neural Network processing multi-band vegetation index histograms (NDVI, EVI, GNDVI).
2. **SpatialGraphNet (Spatial Sub-network):** A GraphSAGE (Graph Sample and Aggregate) sub-network encoding inter-tile spatial adjacency and field layout topology.
3. **TemporalProgressionNet (Temporal Sub-network):** A Bidirectional Long Short-Term Memory (BiLSTM) network capturing sub-daily/daily temporal symptom progression trajectories.
4. **Multi-Task MLP Meta-Learner:** A fusion module concatenating 64-dimensional latent embeddings from all three sub-networks to simultaneously output disease classification and continuous disease severity percentage.
5. **Post-Inference Reliability Pipeline:** A multi-tier safety module incorporating:
   - **Isotonic Regression & Temperature Scaling:** Reduces Expected Calibration Error (ECE) to near 0%.
   - **Entropy-Based OOD Filtering:** Automatically detects and rejects out-of-distribution inputs (e.g., non-leaf objects, corrupted camera inputs).
   - **Exponential Moving Average (EMA) Stabilization:** Smoothes predictions over time to reduce temporal variance.

---

## 6. PATENT CLAIMS (WE CLAIM)

1. **A system for crop disease diagnostic inference comprising:**
   - a spectral feature extraction unit (NGVCNet) configured to extract multi-band spectral features;
   - a spatial feature extraction unit (SpatialGraphNet) comprising a Graph Neural Network configured to model spatial disease propagation across topological plot boundaries;
   - a temporal feature extraction unit (TemporalProgressionNet) comprising a bidirectional recurrent neural network configured to model sequential disease trajectory; and
   - a meta-learner multi-task fusion unit configured to output joint disease classification and severity percentages from combined spatial, spectral, and temporal latent representations.

2. **The system of claim 1, further comprising a post-inference reliability module comprising:**
   - an out-of-distribution (OOD) filter utilizing predictive entropy to flag non-target inputs;
   - a probability calibration unit utilizing isotonic regression to align prediction confidence with empirical accuracy; and
   - a temporal smoother utilizing exponential moving averages to prevent rapid diagnostic oscillation across sequential observation frames.

3. **A method for reliable precision agriculture diagnostics, substantially as herein described with reference to the accompanying specification and architecture.**
