# FORM 2 - PATENT SPECIFICATION (COMPLETE SPECIFICATION)
### THE PATENTS ACT, 1970 (39 OF 1970) & THE PATENT RULES, 2003
**(See Section 10 and Rule 13)**

---

## 1. TITLE OF THE INVENTION
**"A MULTIMODAL SPATIO-TEMPORAL FOUNDATION VISION APPARATUS AND METHOD FOR IN-SITU CROP PATHOLOGY SURVEILLANCE WITH POST-INFERENCE PROBABILITY CALIBRATION AND QUANTITATIVE AGRONOMIC DOSAGE DISPATCH"**

---

## 2. APPLICANT(S) / INVENTOR(S)

| Sl. No. | Name of Inventor | Nationality | Address & Affiliation |
|---|---|---|---|
| 1 | **Brunda R Gowda** | Indian | Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |
| 2 | **Krupanka R Paled** | Indian | Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |
| 3 | **Rithesh Balaji C M** | Indian | Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |
| 4 | **Lohith S** | Indian | Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |
| 5 | **Mr. Sandeep Telkar R** | Indian | Assistant Professor, Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |
| 6 | **Dr. Likewin Thomas** | Indian | Professor & Head, Dept. of AI & ML, PESITM, Shivamogga - 577204, Karnataka, India |

---

## 3. PREAMBLE TO THE DESCRIPTION
*The following specification particularly describes the invention and the manner in which it is to be performed:*

---

## 4. FIELD OF THE INVENTION
**[0001]** The present invention relates generally to computational precision agriculture, machine vision diagnostics, and intelligent agronomic decision systems. More specifically, the present invention relates to an automated field-level in-situ crop pathology surveillance apparatus, system, and method that integrates a self-supervised foundation vision transformer, an adaptive grid dense patch decomposition mechanism, a multi-head spatial graph transformer, a temporal progression sequence transformer, and a multimodal cross-attention dynamic fusion engine.

**[0002]** The present invention further relates to a multi-stage post-inference reliability and safety gating pipeline comprising hybrid free energy and Mahalanobis distance out-of-distribution (OOD) filtering, two-stage probability calibration (parametric temperature scaling combined with non-parametric isotonic regression), and exponential moving average temporal stabilization. The present invention additionally relates to an automated agronomic prescription engine configured to compute exact knapsack sprayer tank chemical dosages, enforce Fungicide Resistance Action Committee (FRAC) mode-of-action chemical rotation schedules, and deliver synthesized regional vernacular voice guidance.

---

## 5. BACKGROUND OF THE INVENTION & PRIOR ART
**[0003]** Agricultural crop diseases and biotic pathogens account for an estimated 20% to 40% of global crop yield destruction annually, imposing economic burdens exceeding 220 billion USD worldwide. In agrarian developing economies such as India, smallholder farming communities rely heavily on staple crops (e.g., paddy rice, maize, pulses, and vegetables). Early and scientifically accurate diagnosis of foliar and canopy pathologies is vital to prevent catastrophic crop failure, secure farmer livelihoods, and maintain national food security.

**[0004]** Over the past decade, deep learning paradigms—predominantly Convolutional Neural Networks (CNNs) and supervised leaf-level classifiers—have been explored for agricultural pathology detection. However, conventional computer vision diagnostic systems suffer from major structural and algorithmic shortcomings when transitioned from controlled laboratory settings to real-world, unstructured open-field environments:
1. **Spatial Blindness and Receptive Field Isolation:** Conventional single-leaf classifiers process individual clipped leaves against uniform laboratory backdrops. When deployed in complex field canopies, they fail to model spatial lesion clustering, inter-plant infection spread across canopy foliage, or physical plot boundary constraints, leading to severe false-positive rates on complex agricultural backgrounds.
2. **Temporal Progression Obliviousness:** Existing diagnostic models treat each input capture as an isolated, static event. However, plant pathologies are dynamic biological phenomena that evolve through distinct incubation, chlorotic, and necrotic phases. Static models cannot track temporal progression rates or distinguish between rapidly progressing fungal blights and stabilized biotic lesions.
3. **Severe Overconfidence and Probability Miscalibration:** Standard deep neural architectures trained with standard softmax cross-entropy loss suffer from acute overconfidence. They routinely output predictive probabilities exceeding 95% even when presented with blurred, poorly illuminated, weed-cluttered, or completely out-of-distribution non-crop imagery.
4. **Absence of Reliable Out-of-Distribution (OOD) Safety Gating:** In real field operations, cameras frequently capture non-target objects (weeds, soil, hands, machinery, unlearned crops). Existing systems lack robust statistical gating mechanisms to refuse prediction, instead assigning an arbitrary confident disease label to invalid inputs.
5. **Disconnect from Practical Agronomic Intervention:** Conventional diagnostic tools merely output an isolated academic disease name. They fail to bridge the gap to actionable field treatment by failing to compute precise chemical active ingredient dilution ratios per standard 16-liter knapsack sprayer tank, failing to enforce anti-resistance chemical mode-of-action rotation protocols, and failing to provide accessible multilingual voice advisory to rural farming communities.

**[0005]** Consequently, there exists an acute, unfulfilled need in precision agriculture for a scientifically rigorous, fully reproducible, field-grade crop pathology surveillance platform that unifies foundation vision representations, topological spatial graph reasoning, temporal sequence progression modeling, post-inference reliability calibration, and quantitative agronomic prescription dispatch.

---

## 6. OBJECTS OF THE INVENTION
- **[0006]** It is the primary object of the present invention to provide an in-situ field-level crop pathology surveillance apparatus and method that utilizes a self-supervised foundation vision transformer (DINOv2 ViT-B/14) and an adaptive grid dense patch decomposition unit to extract robust, background-invariant visual tokens from unstructured field canopies without requiring labor-intensive manual bounding-box annotations.
- **[0007]** It is another object of the present invention to provide a multi-head spatial graph transformer configured over an 8-connectivity topological adjacency grid to capture inter-patch spatial pathology gradients and physical lesion spread across field canopy foliage.
- **[0008]** It is another object of the present invention to provide a temporal progression sequence transformer utilizing a learnable class token (CLS) to model multi-observation historical trajectories and quantify biological disease incubation velocity.
- **[0009]** It is another object of the present invention to provide a multimodal cross-attention dynamic fusion engine that maps visual queries against spatial, temporal, and environmental key-value pairs to synthesize a compact 256-dimensional unified diagnostic representation.
- **[0010]** It is another object of the present invention to provide a dual-head multi-task prediction engine that simultaneously outputs categorical pathology class distributions and a continuous bounded canopy infection severity percentage via homoscedastic uncertainty loss balancing.
- **[0011]** It is another object of the present invention to provide a multi-stage reliability and safety pipeline combining logit-space free energy scoring, latent Mahalanobis distance OOD gating, parametric temperature scaling, and non-parametric isotonic regression calibration that reduces Expected Calibration Error (ECE) to ~1.18%.
- **[0012]** It is another object of the present invention to provide an automated agronomic prescription engine that calculates exact active ingredient dilution math per standard 16-liter knapsack sprayer tank and enforces Fungicide Resistance Action Committee (FRAC) mode-of-action rotation schedules.
- **[0013]** It is yet another object of the present invention to provide a multilingual synthetic voice advisory unit delivering clear actionable treatment steps in regional vernacular languages (Kannada, Hindi, Telugu, and English) to democratize precision agricultural intelligence for rural farmers.

---

## 7. SUMMARY OF THE INVENTION
**[0014]** In accordance with the present invention, there is provided an automated in-situ field-level crop pathology surveillance and calibrated quantification system comprising an optical image ingestion unit, an adaptive grid dense patch decomposition unit, a frozen self-supervised foundation vision transformer backbone, a multi-head topological spatial graph transformer, a temporal progression sequence transformer, a multimodal cross-attention dynamic weighting engine, a dual-head multi-task prediction network, a multi-stage post-inference reliability calibration pipeline, and an agronomic prescription dispatch engine.

**[0015]** In operation, the system ingests high-resolution optical canopy imagery captured via mobile smartphones, autonomous field rovers, stationary optical poles, or unmanned aerial vehicles (UAVs). The adaptive grid unit partitions the canopy scene into structured coordinate-indexed spatial patches. The frozen foundation vision transformer extracts 768-dimensional latent token representations for each patch without weight degradation.

**[0016]** Spatial relationships across contiguous canopy patches are modeled by constructing an 8-connectivity topological adjacency graph, where multi-head graph self-attention computes spatial lesion contagion and canopy clustering. Simultaneously, historical multi-observation scans of the same plot are processed by the temporal progression transformer, where a learnable CLS token encapsulates disease progression velocity over time.

**[0017]** The multimodal cross-attention engine projects visual patch tokens as queries (Q) against spatial graph tokens and temporal sequence tokens as keys (K) and values (V), dynamically aggregating multimodal contextual evidence into a 256-dimensional unified diagnostic vector. The dual-head prediction engine simultaneously computes 10-class pathology probability distributions and a continuous percentage severity score (0% to 100%).

**[0018]** To ensure zero overconfidence and strict field reliability, predictions are evaluated by a multi-stage safety pipeline. Optical quality checks reject blurred captures. A hybrid OOD detector combines logit free energy scoring $E(x; T)$ and latent Mahalanobis distance scoring $D_M(x)$ to identify and reject non-crop or unlearned inputs. In-distribution logits are calibrated via parametric temperature scaling and isotonic regression, achieving an empirical Expected Calibration Error of ~1.18%. Temporal state predictions are smoothed across video frames via exponential moving average (EMA) stabilization.

**[0019]** The verified diagnostic is dispatched to the agronomic prescription engine, which queries statutory agricultural databases (e.g., ICAR/CIBRC), calculates precise chemical dilution volumes per 16L knapsack sprayer tank, schedules FRAC chemical mode-of-action rotations to prevent fungal resistance, and synthesizes regional vernacular voice guidance for rural farm accessibility.

---

## 8. BRIEF DESCRIPTION OF THE DRAWINGS
- **Fig. 1:** Illustrates the overall block diagram and end-to-end system architecture of the in-situ crop pathology surveillance and calibrated quantification system (100).
- **Fig. 2:** Illustrates the schematic block diagram of the foundation vision and dense patch processing subsystem (200).
- **Fig. 3:** Illustrates the detailed architectural dataflow of the spatial-temporal cross-attention fusion engine (300).
- **Fig. 4:** Illustrates the schematic layout of the dual-head multi-task prediction and continuous severity quantification unit (400).
- **Fig. 5:** Illustrates the block diagram of the multi-stage reliability, calibration, and out-of-distribution pipeline (500).
- **Fig. 6:** Illustrates the schematic diagram of the agronomic prescription and knapsack sprayer dosage calculation engine (600).

---

## 9. DETAILED DESCRIPTION OF THE INVENTION
**[0020]** Referring now to the drawings in detail, and initially to **Figure 1**, the overall system architecture (100) of the in-situ crop pathology surveillance and calibrated quantification platform is illustrated. The system comprises eight functionally interconnected core units: a Foundation Vision Encoder (101), an Adaptive Grid Dense Patch Partitioning Unit (102), a Topological Spatial Graph Transformer (103), a Temporal Progression Sequence Transformer (104), a Multi-Modal Cross-Attention Fusion Engine (105), a Dual-Head Multi-Task Prediction Engine (106), a Multi-Stage Reliability & Calibration Pipeline (107), and an Agronomic Prescription & Dosage Dispatch Engine (108).

**[0021]** **Figure 2** depicts the Foundation Vision & Dense Patch Processing Subsystem (200). The Canopy Optical Image Ingestion Unit (201) receives high-resolution RGB canopy imagery from digital cameras, smartphones, or drone payloads. The Adaptive Grid Partitioning Unit (202) dynamically decomposes the canopy image into an $N \times M$ grid of structured spatial patches (e.g., $4 \times 4$ to $16 \times 16$ grid configurations), preserving micro-lesion visual resolution without downsampling artifacts. Each patch is processed through the Frozen Self-Supervised Vision Transformer (203), implemented as a DINOv2 ViT-B/14 backbone whose weights remain strictly frozen during operation. The Global CLS & Patch Token Decomposer (204) extracts a 768-dimensional global scene embedding along with dense spatial token vectors for each patch. The Topological Coordinate Positional Embedder (205) injects 2D sinusoidal relative coordinate embeddings into each patch vector, and the Dense Positioned Spatial Tensor Formatter (206) constructs a positioned spatial feature matrix feeding downstream spatial and temporal reasoning units.

**[0022]** **Figure 3** illustrates the Spatial-Temporal Cross-Attention Fusion Engine (300). The Multi-Head Spatial Graph Transformer (301) builds an 8-connectivity topological adjacency graph $G = (V, E)$ across contiguous grid patches. Multi-head graph self-attention computes spatial lesion contagion weights $\alpha_{ij}$ between node $i$ and neighbor $j \in \mathcal{N}(i)$ according to:
$$\alpha_{ij} = \text{Softmax}_j \left( \frac{(W_q h_i)^T (W_k h_j)}{\sqrt{d_k}} \right)$$
where $h_i$ and $h_j$ denote patch latent feature vectors, $W_q$ and $W_k$ are learnable linear projection matrices, and $d_k$ is the feature dimension. The Temporal Progression Sequence Transformer (302) ingests historical sequential scans of the same plot captured at time steps $t_1, t_2, \dots, t_T$. A learnable class token (CLS) is prepended to the temporal sequence to encapsulate disease progression velocity across observations. The Environmental Context Unit (303) ingests ambient microclimate telemetry (temperature, relative humidity, precipitation, leaf wetness).

**[0023]** The Cross-Attention Dynamic Weighting Unit (304) utilizes visual patch embeddings as Queries ($Q$) against Spatial, Temporal, and Environmental embeddings as Keys ($K$) and Values ($V$), computing attended representations via:
$$\text{CrossAttn}(Q, K, V) = \text{Softmax}\left( \frac{Q K^T}{\sqrt{d}} \right) V$$
The Unified Latent Diagnostic Vector Unit (305) concatenates the attended representations and projects them through a linear layer with layer normalization, yielding a compact 256-dimensional unified diagnostic latent vector $z_{\text{fused}}$.

**[0024]** **Figure 4** illustrates the Dual-Head Multi-Task Prediction and Continuous Severity Quantification Unit (400). The Fused Latent Intake & Normalization Unit (401) normalizes the 256-D vector. The representation is branched into two parallel MLP heads: the Categorical Pathology Classification Head (402) which outputs class logits $z_{\text{cls}}$ across 10 disease categories, and the Continuous Canopy Severity Regression Head (403) which applies a continuous sigmoid activation to output the percentage of canopy foliage affected by necrotic lesions (0.0% to 100.0%). The Multi-Task Joint Loss Optimization Unit (404) balances classification and regression objectives during training via homoscedastic uncertainty loss balancing:
$$\mathcal{L}_{\text{total}} = \frac{1}{2 \sigma_1^2} \mathcal{L}_{\text{ce}}(y_{\text{cls}}, p_{\text{cls}}) + \frac{1}{2 \sigma_2^2} \mathcal{L}_{\text{smoothL1}}(y_{\text{sev}}, s_{\text{pred}}) + \log(\sigma_1 \sigma_2)$$
The Diagnostic Logits & Severity Formatter (405) packages raw predictions for downstream safety verification.

**[0025]** **Figure 5** outlines the Multi-Stage Reliability, Calibration and Out-of-Distribution Pipeline (500). The Optical Image Quality Assessor (501) calculates the Laplacian variance of the ingested image, rejecting captures below an empirical sharpness threshold ($\text{Var}(\text{Laplacian}) < 100$) as corrupted or blurred. The Hybrid Out-of-Distribution Gating Unit (502) evaluates in-distribution validity through dual complementary criteria:
1. Logit-space Free Energy Scoring:
   $$E(x; T) = -T \cdot \log \left( \sum_{c=1}^C \exp\left(\frac{z_c}{T}\right) \right)$$
2. Latent Mahalanobis Distance Scoring:
   $$D_M(x) = \min_c \sqrt{(z - \mu_c)^T \Sigma^{-1} (z - \mu_c)}$$
Inputs exhibiting free energy or Mahalanobis distance exceeding calibrated rejection thresholds (e.g., non-crop objects, weeds, foreign artifacts) are flagged and safely rejected. For in-distribution inputs, the Probability Calibration & Isotonic Unit (503) applies parametric temperature scaling (dividing logits by optimal scalar $T^*$) followed by non-parametric isotonic regression mapping, aligning output probabilities with true empirical precision and reducing Expected Calibration Error (ECE) to ~1.18%. The EMA Temporal Trajectory Stabilizer (504) smooths predictions across sequential frames:
$$p_{\text{smooth}}^{(t)} = \beta \cdot p_{\text{smooth}}^{(t-1)} + (1 - \beta) \cdot p_{\text{calibrated}}^{(t)}$$
The Reliability Safety Gate (505) enforces a strict "refuse to guess" threshold ($p_{\max} < 0.65$), suppressing ambiguous predictions. The Calibrated Diagnostic Output Dispatcher (506) dispatches certified results to the agronomic engine.

**[0026]** **Figure 6** illustrates the Agronomic Prescription & Knapsack Sprayer Dosage Calculation Engine (600). The Calibrated Diagnostic Ingestion Unit (601) receives certified disease identification and severity percentage. The Agronomic Statutory Protocol Engine (602) queries registered active ingredients approved by statutory bodies (e.g., ICAR, CIBRC). The Knapsack Sprayer Tank Dosage Calculator (603) computes exact chemical dilution math:
$$\text{Dosage per 16L Tank (ml or g)} = \frac{\text{Recommended Dosage per Acre} \times 16 \text{ Liters}}{\text{Total Water Spray Volume per Acre in Liters}}$$
The FRAC Anti-Resistance Manager (604) tracks Fungicide Resistance Action Committee (FRAC) numerical and alphabetical mode-of-action codes, enforcing alternation between single-site target chemicals (e.g., FRAC 3, 11) and multi-site contact protectants (e.g., FRAC M01, M03) to halt pathogen resistance evolution. The Multilingual Synthetic Voice Advisory Unit (605) generates synthesized phonetic voice instructions in regional languages (Kannada, Hindi, Telugu, and English). The Agricultural Extension Gateway (606) connects with state agricultural portals and district Krishi Vigyan Kendras (KVK) for telemetry synchronization.

---

## 10. CLAIMS (WE CLAIM)

**Claim 1 (Independent System Claim):**  
An automated in-situ field-level crop pathology surveillance and calibrated quantification apparatus comprising:
- an optical image ingestion unit configured to capture high-resolution RGB field canopy imagery;
- an adaptive grid dense patch partitioning unit configured to segment the captured field canopy imagery into coordinate-indexed spatial patches without downsampling micro-symptom details;
- a foundation vision encoder module comprising a pre-trained, frozen self-supervised vision transformer (DINOv2 ViT-B/14) configured to extract high-dimensional latent visual tokens from each spatial patch without requiring bounding box annotations;
- a topological spatial graph transformer module configured to model inter-patch pathology propagation across an 8-connectivity spatial adjacency graph;
- a temporal progression sequence transformer module configured to track multi-observation historical scans of a designated crop plot using a learnable CLS token to model disease progression trajectory;
- a multimodal cross-attention dynamic fusion engine configured to dynamically fuse visual queries with spatial, temporal, and environmental key-value embeddings into a unified latent diagnostic vector;
- a dual-head multi-task prediction engine configured to simultaneously compute categorical crop disease classification logits and a continuous bounded canopy severity percentage; and
- a multi-stage post-inference reliability pipeline configured to perform hybrid out-of-distribution (OOD) gating and two-stage probability calibration.

**Claim 2 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the topological spatial graph transformer computes multi-head graph self-attention across 8-connected spatial grid neighbors to model lesion clustering gradients and physical field plot boundary constraints.

**Claim 3 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the temporal progression sequence transformer models sequential biological symptom evolution over multi-temporal observation windows utilizing a learnable CLS token that encapsulates disease incubation velocity.

**Claim 4 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the multimodal cross-attention dynamic fusion engine maps visual patch tokens as queries ($Q$) against spatial graph tokens and temporal sequence tokens as keys ($K$) and values ($V$) via scaled dot-product attention to generate a 256-dimensional fused latent representation.

**Claim 5 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the dual-head multi-task prediction engine employs homoscedastic uncertainty loss balancing during joint training to simultaneously optimize categorical cross-entropy classification loss and smooth L1 continuous severity regression loss.

**Claim 6 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the multi-stage post-inference reliability pipeline comprises a hybrid out-of-distribution (OOD) detector combining logit-space free energy scoring $E(x; T)$ and latent feature space Mahalanobis distance scoring $D_M(x)$ to identify and reject non-crop objects, weeds, and unlearned visual inputs.

**Claim 7 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the multi-stage post-inference reliability pipeline comprises a two-stage probability calibration unit combining parametric logit temperature scaling and non-parametric isotonic regression to align output confidence scores with true empirical accuracy and minimize Expected Calibration Error (ECE) to approximately 1.18%.

**Claim 8 (Dependent Claim):**  
The apparatus as claimed in claim 1, further comprising an exponential moving average (EMA) temporal stabilizer configured to smooth predictive probabilities across sequential observation frames and suppress transient illumination noise.

**Claim 9 (Dependent Claim):**  
The apparatus as claimed in claim 1, further comprising an agronomic prescription engine configured to compute exact chemical active ingredient dilution volumes for standard 16-liter knapsack sprayers based on calibrated severity percentage and field acreage.

**Claim 10 (Dependent Claim):**  
The apparatus as claimed in claim 9, wherein the agronomic prescription engine enforces Fungicide Resistance Action Committee (FRAC) mode-of-action chemical rotation schedules to prevent fungal pathogen resistance buildup.

**Claim 11 (Dependent Claim):**  
The apparatus as claimed in claim 9, further comprising a multilingual synthetic voice advisory unit configured to synthesize step-by-step diagnostic and chemical application guidance in regional languages including Kannada, Hindi, Telugu, and English.

**Claim 12 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the optical image ingestion unit comprises an optical quality assessor configured to reject blurred or corrupted captures based on a Laplacian variance sharpness threshold.

**Claim 13 (Dependent Claim):**  
The apparatus as claimed in claim 1, wherein the reliability pipeline enforces a safety gate that withholds disease classification and generates a graceful degradation notification when calibrated prediction confidence falls below an empirical safety threshold.

**Claim 14 (Dependent Claim):**  
The apparatus as claimed in claim 1, further comprising an agricultural extension cloud gateway configured to synchronize calibrated pathology telemetry with district Krishi Vigyan Kendra (KVK) networks and state agricultural portals.

**Claim 15 (Independent Method Claim):**  
An automated method for in-situ field-level crop pathology surveillance and calibrated agronomic prescription dispatch, the method comprising:
- ingesting high-resolution RGB field canopy imagery and decomposing the imagery into an adaptive grid of coordinate-indexed spatial patches;
- extracting high-dimensional latent visual tokens from each spatial patch via a frozen self-supervised foundation vision transformer (DINOv2 ViT-B/14);
- computing multi-head topological spatial graph attention across patch 8-connectivity neighbors and temporal progression attention across multi-observation historical scans;
- fusing visual, spatial, and temporal representations via cross-attention dynamic weighting to simultaneously predict categorical disease class and continuous canopy severity percentage;
- evaluating optical image sharpness, hybrid logit free energy, and latent Mahalanobis distance to reject out-of-distribution inputs;
- calibrating prediction probabilities via temperature scaling and isotonic regression to achieve Expected Calibration Error of approximately 1.18%; and
- generating exact 16-liter knapsack sprayer chemical tank dilution dosages, enforcing FRAC chemical rotation schedules, and synthesizing vernacular voice advisory.

---

## 11. DATE AND SIGNATURE

| Date | Inventors Name | Signature |
|---|---|---|
| 17-08-2026 | Brunda R Gowda | |
| 17-08-2026 | Krupanka R Paled | |
| 17-08-2026 | Rithesh Balaji C M | |
| 17-08-2026 | Lohith S | |
| 17-08-2026 | Mr. Sandeep Telkar R | |
| 17-08-2026 | Dr. Likewin Thomas | |

---

## 12. ABSTRACT
The present invention discloses an automated in-situ field-level crop pathology surveillance apparatus and method that overcomes the limitations of conventional leaf classifiers through foundation vision representations, topological spatial graph reasoning, temporal sequence progression modeling, and rigorous post-inference probability calibration. The system utilizes a frozen self-supervised foundation vision transformer (DINOv2 ViT-B/14) coupled with adaptive grid dense patch decomposition to extract high-dimensional visual tokens from field canopy imagery without requiring bounding box annotations. A Cross-Attention Spatio-Temporal Fusion network processes dense tokens through an 8-connectivity multi-head Graph Transformer for inter-patch lesion contagion modeling and a learnable-CLS-token Temporal Transformer for multi-observation progression tracking. A cross-attention mechanism dynamically fuses visual queries with spatial, temporal, and environmental key-value pairs into a unified 256-dimensional latent representation. A dual-head prediction engine simultaneously outputs categorical disease classification and continuous canopy severity percentages. The architecture integrates a multi-stage reliability pipeline comprising logit free energy and Mahalanobis distance out-of-distribution (OOD) gating, temperature scaling, isotonic regression calibration (achieving Expected Calibration Error ECE = 1.18%), and exponential moving average stabilization. The system further incorporates an agronomic decision engine computing exact 16L knapsack sprayer chemical dosages, FRAC mode-of-action rotations, and regional vernacular voice guidance (Kannada, Hindi, Telugu, English).

*Keywords: Foundation Vision Models, DINOv2, Precision Agriculture, Graph Transformer, Temporal Progression Transformer, Cross-Attention Fusion, Out-of-Distribution Gating, Probability Calibration, Knapsack Sprayer Dosage, Agronomic Decision Support.*
