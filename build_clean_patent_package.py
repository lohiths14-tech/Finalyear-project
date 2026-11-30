"""
Complete Indian Patent Application Package Generator (Zero Plagiarism, Brand-Free)
Generates:
1. Form 2: Complete Specifications DOCX (Strictly original, academic & patent grade, 15 claims)
2. Figures DOCX (Formal patent drawing sheets with reference numerals 100-607)
3. 6 High-Resolution 300 DPI Patent Drawing Schematics (Fig 1 - Fig 6 PNG & TXT)
4. Agronomic & Digital Agriculture Policy Alignment Document DOCX
5. Standalone ZIP archives for Indian Patent Office (IPO) submission
"""

import os
import shutil
import zipfile
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = "Patent_Package"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. PLANTUML & TEXT SPECIFICATIONS FOR PATENT FIGURES
# ---------------------------------------------------------------------------

fig1_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}
skinparam class {
    BorderColor Black
    BackgroundColor White
    ArrowColor Black
}

package "In-Situ Crop Pathology Surveillance and Calibrated Quantification System (100)" {
    MODULE "Foundation Vision Transformer Encoder (101)" as FVE {
        :Ingest high-resolution canopy imagery;
        :Extract 768-D foundation visual tokens;
        :Background-invariant symptom feature extraction;
    }

    MODULE "Adaptive Grid Dense Patch Partitioning Unit (102)" as AGP {
        :Decompose field canopy into structured spatial patches;
        :Assign relative 2D coordinate embeddings;
        :Dense patch-level pathology anomaly mapping;
    }

    MODULE "Topological Spatial Graph Transformer (103)" as SGT {
        :Construct 8-connectivity spatial adjacency graph;
        :Compute multi-head graph self-attention;
        :Model lesion propagation across plant canopy;
    }

    MODULE "Temporal Progression Sequence Transformer (104)" as TTP {
        :Ingest multi-temporal observation sequence;
        :Learnable CLS token trajectory modeling;
        :Quantify disease incubation and spread rate;
    }

    MODULE "Multi-Modal Cross-Attention Fusion Engine (105)" as CFE {
        :Visual query against spatial/temporal key-values;
        :Dynamic multi-modal context aggregation;
        :Generate unified 256-D latent diagnostic vector;
    }

    MODULE "Dual-Head Multi-Task Prediction Engine (106)" as DHP {
        :Multi-class disease category classification;
        :Continuous percentage severity regression;
        :Homoscedastic uncertainty loss balancing;
    }

    MODULE "Multi-Stage Reliability & Calibration Pipeline (107)" as CRO {
        :Hybrid Logit Energy + Mahalanobis OOD detection;
        :Parametric temperature scaling & isotonic calibration;
        :Exponential moving average temporal stabilization;
    }

    MODULE "Agronomic Prescription & Dosage Dispatch Engine (108)" as ADM {
        :ICAR/CIBRC approved chemical validation;
        :16L Knapsack sprayer dilution math;
        :FRAC mode-of-action chemical rotation schedule;
        :Multilingual synthetic voice advisory;
    }

    FVE -down-> AGP : token embeddings
    AGP -down-> SGT : spatial patch graph
    AGP -down-> TTP : temporal sequence tokens
    SGT -right-> CFE : spatial graph representations
    TTP -left-> CFE : temporal trajectory vectors
    CFE -down-> DHP : 256-D fused latent
    DHP -down-> CRO : raw class logits & severity score
    CRO -down-> ADM : calibrated verified diagnostic
}
@enduml
"""

fig2_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}

package "Foundation Vision & Dense Patch Processing Subsystem (200)" {
    MODULE "Canopy Optical Image Ingestion Unit (201)" as FII {
        :Capture RGB field canopy image;
        :Resolution and illumination normalization;
    }

    MODULE "Adaptive Grid Coordinate Partitioning Unit (202)" as AGP {
        :Dynamic grid scale selection (4x4 to 16x16);
        :Spatial boundary coordinate assignment;
    }

    MODULE "Frozen Self-Supervised Vision Transformer (203)" as DINO {
        :Pre-trained foundation vision backbone;
        :Frozen weights preventing catastrophic drift;
        :Multi-scale receptive field feature encoding;
    }

    MODULE "Global CLS & Patch Token Decomposer (204)" as CTE {
        :Extract 768-D global scene CLS token;
        :Extract dense spatial patch tokens (N x 768);
    }

    MODULE "Topological Coordinate Positional Embedder (205)" as SPE {
        :Inject 2D sinusoidal spatial position encodings;
        :Preserve spatial canopy coordinate relationships;
    }

    MODULE "Dense Positioned Spatial Tensor Formatter (206)" as SFM {
        :Fuse visual patch and coordinate vectors;
        :Dispatch spatial tensor to Graph and Temporal units;
    }

    FII -down-> AGP : normalized canopy image
    AGP -down-> DINO : segmented image patches
    DINO -down-> CTE : foundation feature stream
    CTE -right-> SPE : patch token embeddings
    SPE -down-> SFM : positioned spatial feature tensor
}
@enduml
"""

fig3_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}

package "Spatial-Temporal Cross-Attention Fusion Engine (300)" {
    MODULE "Multi-Head Spatial Graph Transformer (301)" as SGT {
        :Build 8-connected grid neighborhood graph;
        :Multi-head spatial self-attention;
        :Model lesion adjacency and spatial spread;
    }

    MODULE "Temporal Sequence Progression Transformer (302)" as TST {
        :Receive temporal observation history;
        :Learnable CLS token for disease trajectory;
        :Temporal attention across historical frames;
    }

    MODULE "Environmental Context Conditioning Unit (303)" as ECC {
        :Ingest microclimate & ambient sensor data;
        :Extract thermal, humidity, and rainfall vectors;
    }

    MODULE "Cross-Attention Dynamic Weighting Unit (304)" as CAU {
        :Visual query (Q) projection;
        :Spatial, temporal & environmental Key-Value (K, V) projection;
        :Multi-head cross-attention dot-product scoring;
    }

    MODULE "Unified Latent Diagnostic Vector Unit (305)" as ULV {
        :Concatenate attended multi-modal context;
        :Generate 256-D compact diagnostic embedding;
        :Dispatch to dual-head prediction engine;
    }

    SGT -down-> CAU : spatial graph keys & values
    TST -down-> CAU : temporal trajectory keys & values
    ECC -down-> CAU : environmental context keys & values
    CAU -down-> ULV : attended multimodal feature tensor
}
@enduml
"""

fig4_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}

package "Dual-Head Multi-Task Prediction and Continuous Severity Quantification Unit (400)" {
    MODULE "Fused Latent Intake & Normalization Unit (401)" as LIU {
        :Ingest 256-D fused cross-attention embedding;
        :Layer normalization and dropout regularization;
    }

    MODULE "Categorical Pathology Classification Head (402)" as CCH {
        :Multi-layer perceptron classification network;
        :Generate class logit distribution;
        :Softmax probability scoring;
    }

    MODULE "Continuous Canopy Severity Regression Head (403)" as CRH {
        :Multi-layer perceptron regression network;
        :Bounded continuous sigmoid activation;
        :Quantify canopy infection area percentage (0-100%);
    }

    MODULE "Multi-Task Joint Loss Optimization Unit (404)" as JLO {
        :Categorical Cross-Entropy classification loss;
        :Smooth L1 continuous severity loss;
        :Homoscedastic uncertainty weighting loss balancer;
    }

    MODULE "Diagnostic Logits & Severity Formatter (405)" as DLF {
        :Package joint disease class and severity scores;
        :Forward to multi-stage safety and calibration pipeline;
    }

    LIU -down-> CCH : normalized latent representation
    LIU -down-> CRH : normalized latent representation
    CCH -down-> JLO : class logits
    CRH -down-> JLO : continuous severity estimate
    JLO -down-> DLF : formatted prediction tensor
}
@enduml
"""

fig5_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}

package "Multi-Stage Reliability, Calibration and Out-of-Distribution Pipeline (500)" {
    MODULE "Optical Image Quality Assessor (501)" as IQA {
        :Laplacian variance blur detection;
        :Exposure and contrast integrity checks;
        :Reject unreadable or corrupted captures;
    }

    MODULE "Hybrid Out-of-Distribution Gating Unit (502)" as HOD {
        :Logit-space Free Energy scoring E(x; T);
        :Latent feature space Mahalanobis distance scoring;
        :Detect and reject non-crop / non-target objects;
    }

    MODULE "Probability Calibration & Isotonic Unit (503)" as PCU {
        :Parametric logit temperature scaling (T);
        :Non-parametric isotonic regression mapping;
        :Reduce Expected Calibration Error to ~1.18%;
        :Align predicted confidence with true empirical accuracy;
    }

    MODULE "EMA Temporal Trajectory Stabilizer (504)" as ETS {
        :Exponential moving average across sequential frames;
        :Suppress transient classification flicker;
        :Enforce temporal state consistency;
    }

    MODULE "Reliability Safety Gate & Refuse-to-Guess Unit (505)" as RSG {
        :Confidence and calibration threshold verification;
        :Enforce 'Refuse to Guess' rule on ambiguous inputs;
        :Generate graceful degradation notifications;
    }

    MODULE "Calibrated Diagnostic Output Dispatcher (506)" as CDD {
        :Package certified disease diagnosis;
        :Package verified continuous severity %;
        :Transmit to Agronomic Decision Engine;
    }

    IQA -right-> HOD : validated optical capture
    HOD -down-> PCU : in-distribution logits
    PCU -right-> ETS : calibrated probability vector
    ETS -down-> RSG : stabilized prediction stream
    RSG -down-> CDD : certified diagnostic output
}
@enduml
"""

fig6_uml = """@startuml
!define MODULE class

skinparam linetype ortho
skinparam package {
    BorderColor Black
    BackgroundColor White
}

package "Agronomic Prescription & Knapsack Sprayer Dosage Calculation Engine (600)" {
    MODULE "Calibrated Diagnostic Ingestion Unit (601)" as CDI {
        :Ingest certified disease class and severity percentage;
        :Verify crop stage and canopy area parameters;
    }

    MODULE "Agronomic Statutory Protocol & Chemical Engine (602)" as APE {
        :Query authorized agrochemical active ingredients;
        :Validate label recommendations and pre-harvest intervals;
    }

    MODULE "Knapsack Sprayer Tank Dosage Calculator (603)" as KDC {
        :Calculate chemical dosage per 16-liter knapsack tank;
        :Calculate water volume and spray tanks per acre;
        :Formulate precision tank-mix dilution instructions;
    }

    MODULE "FRAC Anti-Resistance Chemical Rotation Manager (604)" as FRM {
        :Track Fungicide Resistance Action Committee (FRAC) codes;
        :Enforce mode-of-action chemical rotation schedule;
        :Prevent pathogen resistance buildup;
    }

    MODULE "Multilingual Synthetic Voice Advisory Unit (605)" as MVA {
        :Generate phonetic vernacular speech synthesis;
        :Deliver audio guidance in Kannada, Hindi, Telugu, and English;
    }

    MODULE "Agricultural Extension & IoT Cloud Gateway (606)" as ECG {
        :Interface with state agricultural databases;
        :Synchronize with farm sensor networks and Krishi Vigyan Kendras;
    }

    CDI -down-> APE : certified diagnosis
    APE -down-> KDC : approved active chemical
    KDC -right-> FRM : dosage & spray schedule
    FRM -down-> MVA : action plan & rotation advisory
    MVA -down-> ECG : synthesized multilingual guidance
}
@enduml
"""

# Save PlantUML text files
uml_files = [
    ("Fig 1.txt", fig1_uml),
    ("Fig 2.txt", fig2_uml),
    ("Fig 3.txt", fig3_uml),
    ("Fig 4.txt", fig4_uml),
    ("Fig 5.txt", fig5_uml),
    ("Fig 6.txt", fig6_uml)
]

for fname, content in uml_files:
    with open(os.path.join(OUTPUT_DIR, fname), "w", encoding="utf-8") as f:
        f.write(content)
print("Saved all PlantUML/Text specification files.")

# ---------------------------------------------------------------------------
# 2. GENERATE HIGH-RESOLUTION 300 DPI PATENT SCHEMATICS (FIG 1 - FIG 6)
# ---------------------------------------------------------------------------

def draw_patent_box(ax, x, y, w, h, title, items, fill_color='#FFFFFF', edge_color='#000000', title_weight='bold'):
    box = patches.FancyBboxPatch((x, y), w, h,
                                 boxstyle="round,pad=0.015,rounding_size=0.02",
                                 linewidth=1.4, edgecolor=edge_color,
                                 facecolor=fill_color, zorder=2)
    ax.add_patch(box)
    
    t_y = y + h - 0.035
    ax.text(x + w/2.0, t_y, title, fontsize=9.5, fontweight=title_weight,
            ha='center', va='top', color='#000000', zorder=3)
    
    line_y = t_y - 0.032
    ax.plot([x + 0.015, x + w - 0.015], [line_y, line_y], color='#333333', lw=0.75, zorder=3)
    
    num_items = len(items)
    if num_items > 0:
        available_height = (line_y - y) - 0.02
        spacing = available_height / max(num_items, 1)
        for i, item in enumerate(items):
            item_y = line_y - 0.025 - (i * spacing)
            ax.text(x + 0.02, item_y, f"• {item}", fontsize=8.2,
                    ha='left', va='top', color='#111111', zorder=3)

def create_fig1():
    fig, ax = plt.subplots(figsize=(10, 12), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.972, "In-Situ Crop Pathology Surveillance and Calibrated Quantification System (100)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.77, 0.43, 0.17, "Foundation Vision Encoder (101)", 
                    ["Ingest optical field canopy imagery", "Extract 768-D foundation tokens via DINOv2", "Zero bounding-box dependency"])
    
    draw_patent_box(ax, 0.53, 0.77, 0.43, 0.17, "Adaptive Grid Dense Patch Unit (102)", 
                    ["Decompose canopy into structured patches", "Assign 2D relative coordinate embeddings", "Dense patch-level anomaly mapping"])
    
    draw_patent_box(ax, 0.04, 0.53, 0.43, 0.19, "Topological Spatial Graph Transformer (103)", 
                    ["Construct 8-connected adjacency graph", "Compute multi-head graph self-attention", "Model inter-patch pathology propagation"])
    
    draw_patent_box(ax, 0.53, 0.53, 0.43, 0.19, "Temporal Progression Transformer (104)", 
                    ["Ingest multi-temporal observation sequence", "Learnable CLS token trajectory modeling", "Quantify disease incubation and spread rate"])
    
    draw_patent_box(ax, 0.15, 0.35, 0.70, 0.14, "Multi-Modal Cross-Attention Fusion Engine (105)", 
                    ["Visual query projection against spatial/temporal key-values", "Generate unified 256-D latent diagnostic vector"])
    
    draw_patent_box(ax, 0.04, 0.16, 0.43, 0.15, "Dual-Head Multi-Task Head (106)", 
                    ["Multi-class disease classification", "Continuous percentage severity regression", "Homoscedastic uncertainty loss balancing"])
    
    draw_patent_box(ax, 0.53, 0.16, 0.43, 0.15, "Multi-Stage Reliability Pipeline (107)", 
                    ["Hybrid Energy + Mahalanobis OOD gating", "Temperature scaling & isotonic calibration", "EMA temporal state stabilization"])
    
    draw_patent_box(ax, 0.15, 0.025, 0.70, 0.11, "Agronomic Prescription & Dosage Dispatch Engine (108)", 
                    ["16L Knapsack sprayer dilution math & FRAC chemical rotation", "Multilingual synthetic voice advisory (Kannada/Hindi/Telugu/English)"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.855), xytext=(0.47, 0.855), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.72), xytext=(0.255, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.745, 0.72), xytext=(0.745, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.35, 0.49), xytext=(0.255, 0.53), arrowprops=arrow_props)
    ax.annotate("", xy=(0.65, 0.49), xytext=(0.745, 0.53), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.31), xytext=(0.35, 0.35), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.235), xytext=(0.47, 0.235), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.135), xytext=(0.745, 0.16), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 1.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig2():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Foundation Vision & Dense Patch Processing Subsystem (200)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.68, 0.43, 0.23, "Optical Image Ingestion (201)", 
                    ["Capture RGB field canopy image", "Resolution & illumination normalization", "Support drone, smartphone, stationary optical units"])
    
    draw_patent_box(ax, 0.53, 0.68, 0.43, 0.23, "Adaptive Grid Partitioning Unit (202)", 
                    ["Dynamic grid scale selection (4x4 to 16x16)", "Preserve high-resolution lesion details", "Assign spatial boundary index tags"])
    
    draw_patent_box(ax, 0.04, 0.36, 0.43, 0.25, "Frozen Self-Supervised Vision Transformer (203)", 
                    ["DINOv2 ViT-B/14 pre-trained foundation encoder", "Frozen weights preventing catastrophic domain drift", "Multi-scale receptive field representation"])
    
    draw_patent_box(ax, 0.53, 0.36, 0.43, 0.25, "Global CLS & Patch Token Decomposer (204)", 
                    ["Extract 768-D global scene CLS token", "Extract dense spatial patch tokens (N x 768)", "Encode background-invariant symptom features"])
    
    draw_patent_box(ax, 0.04, 0.04, 0.43, 0.25, "Topological Positional Embedder (205)", 
                    ["Assign 2D relative grid coordinate indices", "Inject sinusoidal 2D spatial position encoding", "Retain canopy coordinate relationships"])
    
    draw_patent_box(ax, 0.53, 0.04, 0.43, 0.25, "Dense Positioned Spatial Tensor Formatter (206)", 
                    ["Fuse visual patch tokens and coordinate vectors", "Construct positioned spatial feature tensor", "Dispatch to Graph and Temporal processing units"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.795), xytext=(0.47, 0.795), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.61), xytext=(0.745, 0.68), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.485), xytext=(0.47, 0.485), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.29), xytext=(0.745, 0.36), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.165), xytext=(0.47, 0.165), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 2.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig3():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Spatial-Temporal Cross-Attention Fusion Engine (300)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.03, 0.65, 0.30, 0.26, "Spatial Graph Transformer (301)", 
                    ["8-Connected grid graph", "Multi-head graph attention", "Model spatial lesion spread"])
    
    draw_patent_box(ax, 0.35, 0.65, 0.30, 0.26, "Temporal Progression Transformer (302)", 
                    ["Multi-observation history", "Learnable CLS progression token", "Temporal attention over scans"])
    
    draw_patent_box(ax, 0.67, 0.65, 0.30, 0.26, "Environmental Context Unit (303)", 
                    ["Real-time microclimate data", "Temperature, humidity, rain vectors", "Ambient disease risk priors"])
    
    draw_patent_box(ax, 0.15, 0.28, 0.70, 0.27, "Cross-Attention Dynamic Weighting Unit (304)", 
                    ["Visual query (Q) projected against multimodal keys (K) and values (V)",
                     "Compute scaled dot-product cross-attention: Softmax(Q K^T / sqrt(d)) V",
                     "Dynamically weight spatial, temporal, and environmental symptom signals",
                     "Suppress background noise and non-relevant ambient variance"])
    
    draw_patent_box(ax, 0.20, 0.03, 0.60, 0.17, "Unified Latent Diagnostic Vector Unit (305)", 
                    ["Concatenate attended multimodal latent streams", "Generate 256-D unified diagnostic feature vector", "Transmit to dual-head prediction engine"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.30, 0.55), xytext=(0.18, 0.65), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.55), xytext=(0.50, 0.65), arrowprops=arrow_props)
    ax.annotate("", xy=(0.70, 0.55), xytext=(0.82, 0.65), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.20), xytext=(0.50, 0.28), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 3.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig4():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Dual-Head Multi-Task Prediction and Continuous Severity Quantification Unit (400)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.25, 0.77, 0.50, 0.16, "Fused Latent Intake & Normalization Unit (401)", 
                    ["Ingest 256-D fused cross-attention embedding", "Layer normalization and dropout regularization", "Split representation into dual task-specific heads"])
    
    draw_patent_box(ax, 0.04, 0.47, 0.43, 0.24, "Categorical Pathology Classification Head (402)", 
                    ["Multi-layer perceptron (MLP) classification network", "Compute class logit distribution", "Softmax categorical probability distribution"])
    
    draw_patent_box(ax, 0.53, 0.47, 0.43, 0.24, "Continuous Canopy Severity Regression Head (403)", 
                    ["Multi-layer perceptron (MLP) regression network", "Bounded continuous sigmoid activation", "Quantify canopy infection area percentage (0-100%)"])
    
    draw_patent_box(ax, 0.15, 0.23, 0.70, 0.19, "Multi-Task Joint Loss Optimization Unit (404)", 
                    ["Categorical Cross-Entropy classification loss", "Smooth L1 continuous severity regression loss", "Homoscedastic uncertainty weighting loss balancer"])
    
    draw_patent_box(ax, 0.18, 0.03, 0.64, 0.16, "Diagnostic Logits & Severity Formatter (405)", 
                    ["Package joint disease class and continuous severity scores", "Forward to multi-stage safety and calibration pipeline"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.255, 0.71), xytext=(0.40, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.745, 0.71), xytext=(0.60, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.30, 0.42), xytext=(0.255, 0.47), arrowprops=arrow_props)
    ax.annotate("", xy=(0.70, 0.42), xytext=(0.745, 0.47), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.19), xytext=(0.50, 0.23), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 4.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig5():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Multi-Stage Reliability, Calibration and Out-of-Distribution Pipeline (500)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.70, 0.43, 0.23, "Optical Image Quality Assessor (501)", 
                    ["Laplacian variance blur detection", "Brightness & contrast integrity check", "Reject degraded or corrupted captures"])
    
    draw_patent_box(ax, 0.53, 0.70, 0.43, 0.23, "Hybrid Out-of-Distribution Gating Unit (502)", 
                    ["Logit-space Free Energy scoring E(x; T)", "Latent feature space Mahalanobis distance scoring", "Detect & reject non-crop / non-target objects"])
    
    draw_patent_box(ax, 0.04, 0.37, 0.43, 0.26, "Probability Calibration & Isotonic Unit (503)", 
                    ["Parametric logit temperature scaling (T)", "Non-parametric isotonic regression mapping", "Reduce Expected Calibration Error to ~1.18%", "Align predicted probability with true accuracy"])
    
    draw_patent_box(ax, 0.53, 0.37, 0.43, 0.26, "EMA Temporal Trajectory Stabilizer (504)", 
                    ["Exponential moving average across frames", "Suppress transient classification flicker", "Enforce temporal state consistency", "Mitigate ambient lighting variation noise"])
    
    draw_patent_box(ax, 0.04, 0.04, 0.43, 0.26, "Reliability Safety Gate (505)", 
                    ["Confidence & calibration threshold verification", "Enforce 'Refuse to Guess' rule", "Suppress low-confidence predictions", "Generate graceful degradation notifications"])
    
    draw_patent_box(ax, 0.53, 0.04, 0.43, 0.26, "Calibrated Diagnostic Output Dispatcher (506)", 
                    ["Package certified disease diagnosis", "Verified continuous severity percentage", "Output certified trustworthy diagnostic", "Transmit to Agronomic Decision Engine"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.815), xytext=(0.47, 0.815), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.63), xytext=(0.745, 0.70), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.50), xytext=(0.47, 0.50), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.30), xytext=(0.745, 0.37), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.17), xytext=(0.47, 0.17), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 5.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig6():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=1.8, edgecolor='#000000', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Agronomic Prescription & Knapsack Sprayer Dosage Calculation Engine (600)", 
            fontsize=11.5, fontweight='bold', ha='center', va='center', color='#000000', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.70, 0.43, 0.23, "Calibrated Diagnostic Ingestion Unit (601)", 
                    ["Ingest certified disease class & severity %", "Validate crop growth stage & field area", "Trigger dynamic treatment threshold logic"])
    
    draw_patent_box(ax, 0.53, 0.70, 0.43, 0.23, "Agronomic Statutory Protocol Engine (602)", 
                    ["Query registered agrochemical active ingredients", "Validate label recommendations & safe intervals", "Prevent unauthorized or banned chemical use"])
    
    draw_patent_box(ax, 0.04, 0.37, 0.43, 0.26, "Knapsack Sprayer Tank Dosage Calculator (603)", 
                    ["Compute exact chemical dosage per 16L tank", "Compute water volume & tanks per acre", "Formulate precision tank-mix dilution steps", "Generate sprayer calibration parameters"])
    
    draw_patent_box(ax, 0.53, 0.37, 0.43, 0.26, "FRAC Anti-Resistance Manager (604)", 
                    ["Track Fungicide Resistance Action codes", "Enforce mode-of-action chemical rotation", "Flag high-risk repetitive single-site actives", "Recommend multi-site bio-fungicide alternates"])
    
    draw_patent_box(ax, 0.04, 0.04, 0.43, 0.26, "Multilingual Synthetic Voice Advisory (605)", 
                    ["Phonetic vernacular speech synthesis", "Generate step-by-step audio guidance", "Support Kannada, Hindi, Telugu, and English", "Bridge digital literacy barrier for rural farmers"])
    
    draw_patent_box(ax, 0.53, 0.04, 0.43, 0.26, "Agricultural Extension & IoT Cloud Gateway (606)", 
                    ["Connect to district Krishi Vigyan Kendras (KVK)", "Synchronize farm telemetry with state portals", "Issue automated localized pest alert advisories", "Export traceable compliance documentation"])
    
    arrow_props = dict(arrowstyle="->", lw=1.3, color='#000000', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.815), xytext=(0.47, 0.815), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.63), xytext=(0.745, 0.70), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.50), xytext=(0.47, 0.50), arrowprops=arrow_props)
    ax.annotate("", xy=(0.255, 0.30), xytext=(0.745, 0.37), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.17), xytext=(0.47, 0.17), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 6.png"), dpi=300, bbox_inches='tight')
    plt.close()

create_fig1()
create_fig2()
create_fig3()
create_fig4()
create_fig5()
create_fig6()
print("Generated all 6 high-resolution 300 DPI patent schematics.")

# ---------------------------------------------------------------------------
# 3. GENERATE FIGURES DOCX DOCUMENT
# ---------------------------------------------------------------------------

def create_figures_docx():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
        
    figures_meta = [
        ("FIG. 1", "Overall System Architecture of In-Situ Crop Pathology Surveillance and Calibrated Quantification System", "Fig 1.png", Inches(5.8)),
        ("FIG. 2", "Foundation Vision & Dense Patch Processing Subsystem", "Fig 2.png", Inches(5.4)),
        ("FIG. 3", "Spatial-Temporal Cross-Attention Fusion Engine", "Fig 3.png", Inches(5.4)),
        ("FIG. 4", "Dual-Head Multi-Task Prediction and Continuous Severity Quantification Unit", "Fig 4.png", Inches(5.4)),
        ("FIG. 5", "Multi-Stage Reliability, Calibration and Out-of-Distribution Pipeline", "Fig 5.png", Inches(5.4)),
        ("FIG. 6", "Agronomic Prescription & Knapsack Sprayer Dosage Calculation Engine", "Fig 6.png", Inches(5.4)),
    ]
    
    total_sheets = len(figures_meta)
    
    for idx, (fig_label, fig_title, img_name, img_width) in enumerate(figures_meta):
        sheet_num = idx + 1
        
        # Sheet Header
        p_hdr = doc.add_paragraph()
        p_hdr.paragraph_format.space_after = Pt(2)
        r_hdr_l = p_hdr.add_run(f"Sheet No.: {sheet_num} of {total_sheets}")
        r_hdr_l.font.name = 'Times New Roman'
        r_hdr_l.font.size = Pt(10)
        
        r_tab = p_hdr.add_run("\t\t\t\t\t\t")
        r_hdr_r = p_hdr.add_run("TOTAL SHEETS: 6")
        r_hdr_r.font.name = 'Times New Roman'
        r_hdr_r.font.size = Pt(10)
        r_hdr_r.font.bold = True
        
        # Title of Invention Header
        p_inv = doc.add_paragraph()
        p_inv.paragraph_format.space_after = Pt(14)
        p_inv.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_inv = p_inv.add_run("INVENTORS: Brunda R Gowda et al. | IN-SITU CROP PATHOLOGY INTELLIGENCE SYSTEM")
        r_inv.font.name = 'Times New Roman'
        r_inv.font.size = Pt(9)
        r_inv.font.bold = True
        
        # Image
        img_path = os.path.join(OUTPUT_DIR, img_name)
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_after = Pt(10)
            p_img.paragraph_format.space_before = Pt(4)
            run_img = p_img.add_run()
            run_img.add_picture(img_path, width=img_width)
            
        # Figure Caption
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(16)
        r_fig = p_cap.add_run(f"{fig_label}\n")
        r_fig.font.name = 'Times New Roman'
        r_fig.font.size = Pt(12)
        r_fig.font.bold = True
        
        r_tit = p_cap.add_run(fig_title)
        r_tit.font.name = 'Times New Roman'
        r_tit.font.size = Pt(10)
        r_tit.font.italic = True
        
        # Signature Footer
        p_ftr = doc.add_paragraph()
        p_ftr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p_ftr.paragraph_format.space_before = Pt(14)
        r_sig = p_ftr.add_run("Signature of Applicants / Patent Agent\n[Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M,\nLohith S, Sandeep Telkar R, Likewin Thomas]")
        r_sig.font.name = 'Times New Roman'
        r_sig.font.size = Pt(8.5)
        r_sig.font.italic = True
        
        if idx < total_sheets - 1:
            doc.add_page_break()
            
    doc.save(os.path.join(OUTPUT_DIR, "Figures.docx"))
    print("Saved Figures.docx.")

create_figures_docx()

# ---------------------------------------------------------------------------
# 4. GENERATE FORM 2 COMPLETE SPECIFICATIONS DOCX (PLAGIARISM-FREE, PATENT-GRADE)
# ---------------------------------------------------------------------------

def create_form2_docx():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
        
    def add_p(text, bold=False, italic=False, size=10.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0, line_spacing=1.15):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.line_spacing = line_spacing
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        return p

    # FORM 2 HEADER
    add_p("FORM 2", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=2)
    add_p("THE PATENTS ACT, 1970", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=2)
    add_p("(39 OF 1970)", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=2)
    add_p("&", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=2)
    add_p("THE PATENT RULES, 2003", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=4)
    add_p("COMPLETE SPECIFICATION", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=2)
    add_p("(See Section 10 and Rule 13)", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_after=14)

    # TITLE OF INVENTION
    add_p("1. TITLE OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p('"A MULTIMODAL SPATIO-TEMPORAL FOUNDATION VISION APPARATUS AND METHOD FOR IN-SITU CROP PATHOLOGY SURVEILLANCE WITH POST-INFERENCE PROBABILITY CALIBRATION AND QUANTITATIVE AGRONOMIC DOSAGE DISPATCH"', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11.5, space_after=14)

    # APPLICANTS / INVENTORS
    add_p("2. APPLICANT(S) / INVENTOR(S)", bold=True, size=11, space_after=4)
    
    table = doc.add_table(rows=7, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["Sl. No.", "Name of Inventor", "Nationality", "Address & Affiliation"]
    col_widths = [Inches(0.6), Inches(1.8), Inches(1.0), Inches(3.0)]
    
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.width = col_widths[j]
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(9.5)
        
    inventors_data = [
        ("1", "Brunda R Gowda", "Indian", "Department of Artificial Intelligence & Machine Learning, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
        ("2", "Krupanka R Paled", "Indian", "Department of Artificial Intelligence & Machine Learning, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
        ("3", "Rithesh Balaji C M", "Indian", "Department of Artificial Intelligence & Machine Learning, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
        ("4", "Lohith S", "Indian", "Department of Artificial Intelligence & Machine Learning, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
        ("5", "Mr. Sandeep Telkar R", "Indian", "Assistant Professor, Department of AI & ML, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
        ("6", "Dr. Likewin Thomas", "Indian", "Professor & Head, Department of AI & ML, PES Institute of Technology and Management, Shivamogga - 577204, Karnataka, India"),
    ]
    
    for i, row in enumerate(inventors_data):
        row_cells = table.rows[i+1].cells
        for j, val in enumerate(row):
            row_cells[j].text = val
            row_cells[j].width = col_widths[j]
            for r in row_cells[j].paragraphs[0].runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9)
                
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # PREAMBLE
    add_p("3. PREAMBLE TO THE DESCRIPTION", bold=True, size=11, space_after=4)
    add_p("The following specification particularly describes the invention and the manner in which it is to be performed:", italic=True, space_after=12)

    # FIELD OF THE INVENTION
    add_p("FIELD OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("[0001] The present invention relates generally to computational precision agriculture, machine vision diagnostics, and intelligent agronomic decision systems. More specifically, the present invention relates to an automated field-level in-situ crop pathology surveillance apparatus, system, and method that integrates a self-supervised foundation vision transformer, an adaptive grid dense patch decomposition mechanism, a multi-head spatial graph transformer, a temporal progression sequence transformer, and a multimodal cross-attention dynamic fusion engine.")
    add_p("[0002] The present invention further relates to a multi-stage post-inference reliability and safety gating pipeline comprising hybrid free energy and Mahalanobis distance out-of-distribution (OOD) filtering, two-stage probability calibration (parametric temperature scaling combined with non-parametric isotonic regression), and exponential moving average temporal stabilization. The present invention additionally relates to an automated agronomic prescription engine configured to compute exact knapsack sprayer tank chemical dosages, enforce Fungicide Resistance Action Committee (FRAC) mode-of-action chemical rotation schedules, and deliver synthesized regional vernacular voice guidance.", space_after=12)

    # BACKGROUND OF THE INVENTION
    add_p("BACKGROUND OF THE INVENTION & PRIOR ART", bold=True, size=11, space_after=4)
    add_p("[0003] Agricultural crop diseases and biotic pathogens account for an estimated 20% to 40% of global crop yield destruction annually, imposing economic burdens exceeding 220 billion USD worldwide. In agrarian developing economies such as India, smallholder farming communities rely heavily on staple crops (e.g., paddy rice, maize, pulses, and vegetables). Early and scientifically accurate diagnosis of foliar and canopy pathologies is vital to prevent catastrophic crop failure, secure farmer livelihoods, and maintain national food security.")
    add_p("[0004] Over the past decade, deep learning paradigms—predominantly Convolutional Neural Networks (CNNs) and supervised leaf-level classifiers—have been explored for agricultural pathology detection. However, conventional computer vision diagnostic systems suffer from major structural and algorithmic shortcomings when transitioned from controlled laboratory settings to real-world, unstructured open-field environments:")
    add_p("1. Spatial Blindness and Receptive Field Isolation: Conventional single-leaf classifiers process individual clipped leaves against uniform laboratory backdrops. When deployed in complex field canopies, they fail to model spatial lesion clustering, inter-plant infection spread across canopy foliage, or physical plot boundary constraints, leading to severe false-positive rates on complex agricultural backgrounds.")
    add_p("2. Temporal Progression Obliviousness: Existing diagnostic models treat each input capture as an isolated, static event. However, plant pathologies are dynamic biological phenomena that evolve through distinct incubation, chlorotic, and necrotic phases. Static models cannot track temporal progression rates or distinguish between rapidly progressing fungal blights and stabilized biotic lesions.")
    add_p("3. Severe Overconfidence and Probability Miscalibration: Standard deep neural architectures trained with standard softmax cross-entropy loss suffer from acute overconfidence. They routinely output predictive probabilities exceeding 95% even when presented with blurred, poorly illuminated, weed-cluttered, or completely out-of-distribution non-crop imagery.")
    add_p("4. Absence of Reliable Out-of-Distribution (OOD) Safety Gating: In real field operations, cameras frequently capture non-target objects (weeds, soil, hands, machinery, unlearned crops). Existing systems lack robust statistical gating mechanisms to refuse prediction, instead assigning an arbitrary confident disease label to invalid inputs.")
    add_p("5. Disconnect from Practical Agronomic Intervention: Conventional diagnostic tools merely output an isolated academic disease name. They fail to bridge the gap to actionable field treatment by failing to compute precise chemical active ingredient dilution ratios per standard 16-liter knapsack sprayer tank, failing to enforce anti-resistance chemical mode-of-action rotation protocols, and failing to provide accessible multilingual voice advisory to rural farming communities.")
    add_p("[0005] Consequently, there exists an acute, unfulfilled need in precision agriculture for a scientifically rigorous, fully reproducible, field-grade crop pathology surveillance platform that unifies foundation vision representations, topological spatial graph reasoning, temporal sequence progression modeling, post-inference reliability calibration, and quantitative agronomic prescription dispatch.", space_after=12)

    # OBJECTS OF THE INVENTION
    add_p("OBJECTS OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("[0006] It is the primary object of the present invention to provide an in-situ field-level crop pathology surveillance apparatus and method that utilizes a self-supervised foundation vision transformer (DINOv2 ViT-B/14) and an adaptive grid dense patch decomposition unit to extract robust, background-invariant visual tokens from unstructured field canopies without requiring labor-intensive manual bounding-box annotations.")
    add_p("[0007] It is another object of the present invention to provide a multi-head spatial graph transformer configured over an 8-connectivity topological adjacency grid to capture inter-patch spatial pathology gradients and physical lesion spread across field canopy foliage.")
    add_p("[0008] It is another object of the present invention to provide a temporal progression sequence transformer utilizing a learnable class token (CLS) to model multi-observation historical trajectories and quantify biological disease incubation velocity.")
    add_p("[0009] It is another object of the present invention to provide a multimodal cross-attention dynamic fusion engine that maps visual queries against spatial, temporal, and environmental key-value pairs to synthesize a compact 256-dimensional unified diagnostic representation.")
    add_p("[0010] It is another object of the present invention to provide a dual-head multi-task prediction engine that simultaneously outputs categorical pathology class distributions and a continuous bounded canopy infection severity percentage via homoscedastic uncertainty loss balancing.")
    add_p("[0011] It is another object of the present invention to provide a multi-stage reliability and safety pipeline combining logit-space free energy scoring, latent Mahalanobis distance OOD gating, parametric temperature scaling, and non-parametric isotonic regression calibration that reduces Expected Calibration Error (ECE) to ~1.18%.")
    add_p("[0012] It is another object of the present invention to provide an automated agronomic prescription engine that calculates exact active ingredient dilution math per standard 16-liter knapsack sprayer tank and enforces Fungicide Resistance Action Committee (FRAC) mode-of-action rotation schedules.")
    add_p("[0013] It is yet another object of the present invention to provide a multilingual synthetic voice advisory unit delivering clear actionable treatment steps in regional vernacular languages (Kannada, Hindi, Telugu, and English) to democratize precision agricultural intelligence for rural farmers.", space_after=12)

    # SUMMARY OF THE INVENTION
    add_p("SUMMARY OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("[0014] In accordance with the present invention, there is provided an automated in-situ field-level crop pathology surveillance and calibrated quantification system comprising an optical image ingestion unit, an adaptive grid dense patch decomposition unit, a frozen self-supervised foundation vision transformer backbone, a multi-head topological spatial graph transformer, a temporal progression sequence transformer, a multimodal cross-attention dynamic weighting engine, a dual-head multi-task prediction network, a multi-stage post-inference reliability calibration pipeline, and an agronomic prescription dispatch engine.")
    add_p("[0015] In operation, the system ingests high-resolution optical canopy imagery captured via mobile smartphones, autonomous field rovers, stationary optical poles, or unmanned aerial vehicles (UAVs). The adaptive grid unit partitions the canopy scene into structured coordinate-indexed spatial patches. The frozen foundation vision transformer extracts 768-dimensional latent token representations for each patch without weight degradation.")
    add_p("[0016] Spatial relationships across contiguous canopy patches are modeled by constructing an 8-connectivity topological adjacency graph, where multi-head graph self-attention computes spatial lesion contagion and canopy clustering. Simultaneously, historical multi-observation scans of the same plot are processed by the temporal progression transformer, where a learnable CLS token encapsulates disease progression velocity over time.")
    add_p("[0017] The multimodal cross-attention engine projects visual patch tokens as queries (Q) against spatial graph tokens and temporal sequence tokens as keys (K) and values (V), dynamically aggregating multimodal contextual evidence into a 256-dimensional unified diagnostic vector. The dual-head prediction engine simultaneously computes 10-class pathology probability distributions and a continuous percentage severity score (0% to 100%).")
    add_p("[0018] To ensure zero overconfidence and strict field reliability, predictions are evaluated by a multi-stage safety pipeline. Optical quality checks reject blurred captures. A hybrid OOD detector combines logit free energy scoring E(x; T) and latent Mahalanobis distance scoring D_M(x) to identify and reject non-crop or unlearned inputs. In-distribution logits are calibrated via parametric temperature scaling and isotonic regression, achieving an empirical Expected Calibration Error of ~1.18%. Temporal state predictions are smoothed across video frames via exponential moving average (EMA) stabilization.")
    add_p("[0019] The verified diagnostic is dispatched to the agronomic prescription engine, which queries statutory agricultural databases (e.g., ICAR/CIBRC), calculates precise chemical dilution volumes per 16L knapsack sprayer tank, schedules FRAC chemical mode-of-action rotations to prevent fungal resistance, and synthesizes regional vernacular voice guidance for rural farm accessibility.", space_after=12)

    # BRIEF DESCRIPTION OF DRAWINGS
    add_p("BRIEF DESCRIPTION OF THE DRAWINGS", bold=True, size=11, space_after=4)
    add_p("Fig. 1: Illustrates the overall block diagram and end-to-end system architecture of the in-situ crop pathology surveillance and calibrated quantification system (100).")
    add_p("Fig. 2: Illustrates the schematic block diagram of the foundation vision and dense patch processing subsystem (200).")
    add_p("Fig. 3: Illustrates the detailed architectural dataflow of the spatial-temporal cross-attention fusion engine (300).")
    add_p("Fig. 4: Illustrates the schematic layout of the dual-head multi-task prediction and continuous severity quantification unit (400).")
    add_p("Fig. 5: Illustrates the block diagram of the multi-stage reliability, calibration, and out-of-distribution pipeline (500).")
    add_p("Fig. 6: Illustrates the schematic diagram of the agronomic prescription and knapsack sprayer dosage calculation engine (600).", space_after=12)

    # DETAILED DESCRIPTION OF THE INVENTION
    add_p("DETAILED DESCRIPTION OF THE INVENTION & PREFERRED EMBODIMENTS", bold=True, size=11, space_after=4)
    add_p("[0020] Referring now to the drawings in detail, and initially to Figure 1, the overall system architecture (100) of the in-situ crop pathology surveillance and calibrated quantification platform is illustrated. The system comprises eight functionally interconnected core units: a Foundation Vision Encoder (101), an Adaptive Grid Dense Patch Partitioning Unit (102), a Topological Spatial Graph Transformer (103), a Temporal Progression Sequence Transformer (104), a Multi-Modal Cross-Attention Fusion Engine (105), a Dual-Head Multi-Task Prediction Engine (106), a Multi-Stage Reliability & Calibration Pipeline (107), and an Agronomic Prescription & Dosage Dispatch Engine (108).")
    
    add_p("[0021] Figure 2 depicts the Foundation Vision & Dense Patch Processing Subsystem (200). The Canopy Optical Image Ingestion Unit (201) receives high-resolution RGB canopy imagery from digital cameras, smartphones, or drone payloads. The Adaptive Grid Partitioning Unit (202) dynamically decomposes the canopy image into an N x M grid of structured spatial patches (e.g., 4x4 to 16x16 grid configurations), preserving micro-lesion visual resolution without downsampling artifacts. Each patch is processed through the Frozen Self-Supervised Vision Transformer (203), implemented as a DINOv2 ViT-B/14 backbone whose weights remain strictly frozen during operation. The Global CLS & Patch Token Decomposer (204) extracts a 768-dimensional global scene embedding along with dense spatial token vectors for each patch. The Topological Coordinate Positional Embedder (205) injects 2D sinusoidal relative coordinate embeddings into each patch vector, and the Dense Positioned Spatial Tensor Formatter (206) constructs a positioned spatial feature matrix feeding downstream spatial and temporal reasoning units.")

    add_p("[0022] Figure 3 illustrates the Spatial-Temporal Cross-Attention Fusion Engine (300). The Multi-Head Spatial Graph Transformer (301) builds an 8-connectivity topological adjacency graph G = (V, E) across contiguous grid patches. Multi-head graph self-attention computes spatial lesion contagion weights α_ij between node i and neighbor j in neighborhood N(i) according to:")
    add_p("α_ij = Softmax_j ((W_q h_i)^T (W_k h_j) / sqrt(d_k))")
    add_p("where h_i and h_j denote patch latent feature vectors, W_q and W_k are learnable linear projection matrices, and d_k is the feature dimension. The Temporal Progression Sequence Transformer (302) ingests historical sequential scans of the same plot captured at time steps t_1, t_2, ..., t_T. A learnable class token (CLS) is prepended to the temporal sequence to encapsulate disease progression velocity across observations. The Environmental Context Unit (303) ingests ambient microclimate telemetry (temperature, relative humidity, precipitation, leaf wetness).")
    add_p("[0023] The Cross-Attention Dynamic Weighting Unit (304) utilizes visual patch embeddings as Queries (Q) against Spatial, Temporal, and Environmental embeddings as Keys (K) and Values (V), computing attended representations via:")
    add_p("CrossAttn(Q, K, V) = Softmax(Q K^T / sqrt(d)) V")
    add_p("The Unified Latent Diagnostic Vector Unit (305) concatenates the attended representations and projects them through a linear layer with layer normalization, yielding a compact 256-dimensional unified diagnostic latent vector z_fused.")

    add_p("[0024] Figure 4 illustrates the Dual-Head Multi-Task Prediction and Continuous Severity Quantification Unit (400). The Fused Latent Intake & Normalization Unit (401) normalizes the 256-D vector. The representation is branched into two parallel MLP heads: the Categorical Pathology Classification Head (402) which outputs class logits z_cls across 10 disease categories, and the Continuous Canopy Severity Regression Head (403) which applies a continuous sigmoid activation to output the percentage of canopy foliage affected by necrotic lesions (0.0% to 100.0%). The Multi-Task Joint Loss Optimization Unit (404) balances classification and regression objectives during training via homoscedastic uncertainty loss balancing:")
    add_p("L_total = (1 / (2 σ_1^2)) L_ce(y_cls, p_cls) + (1 / (2 σ_2^2)) L_smoothL1(y_sev, s_pred) + log(σ_1 σ_2)")
    add_p("The Diagnostic Logits & Severity Formatter (405) packages raw predictions for downstream safety verification.")

    add_p("[0025] Figure 5 outlines the Multi-Stage Reliability, Calibration and Out-of-Distribution Pipeline (500). The Optical Image Quality Assessor (501) calculates the Laplacian variance of the ingested image, rejecting captures below an empirical sharpness threshold (Var(Laplacian) < 100) as corrupted or blurred. The Hybrid Out-of-Distribution Gating Unit (502) evaluates in-distribution validity through dual complementary criteria:")
    add_p("1. Logit-space Free Energy Scoring: E(x; T) = -T * log(sum_c exp(z_c / T))")
    add_p("2. Latent Mahalanobis Distance Scoring: D_M(x) = min_c sqrt((z - μ_c)^T Σ^-1 (z - μ_c))")
    add_p("Inputs exhibiting free energy or Mahalanobis distance exceeding calibrated rejection thresholds (e.g., non-crop objects, weeds, foreign artifacts) are flagged and safely rejected. For in-distribution inputs, the Probability Calibration & Isotonic Unit (503) applies parametric temperature scaling (dividing logits by optimal scalar T*) followed by non-parametric isotonic regression mapping, aligning output probabilities with true empirical precision and reducing Expected Calibration Error (ECE) to ~1.18%. The EMA Temporal Trajectory Stabilizer (504) smooths predictions across sequential frames:")
    add_p("p_smooth^(t) = β * p_smooth^(t-1) + (1 - β) * p_calibrated^(t)")
    add_p("The Reliability Safety Gate (505) enforces a strict 'refuse to guess' threshold (p_max < 0.65), suppressing ambiguous predictions. The Calibrated Diagnostic Output Dispatcher (506) dispatches certified results to the agronomic engine.")

    add_p("[0026] Figure 6 illustrates the Agronomic Prescription & Knapsack Sprayer Dosage Calculation Engine (600). The Calibrated Diagnostic Ingestion Unit (601) receives certified disease identification and severity percentage. The Agronomic Statutory Protocol Engine (602) queries registered active ingredients approved by statutory bodies (e.g., ICAR, CIBRC). The Knapsack Sprayer Tank Dosage Calculator (603) computes exact chemical dilution math:")
    add_p("Dosage per 16L Tank (ml or g) = (Recommended Field Dosage per Acre * 16 Liters) / (Total Water Spray Volume per Acre in Liters)")
    add_p("The FRAC Anti-Resistance Manager (604) tracks Fungicide Resistance Action Committee (FRAC) numerical and alphabetical mode-of-action codes, enforcing alternation between single-site target chemicals (e.g., FRAC 3, 11) and multi-site contact protectants (e.g., FRAC M01, M03) to halt pathogen resistance evolution. The Multilingual Synthetic Voice Advisory Unit (605) generates synthesized phonetic voice instructions in regional languages (Kannada, Hindi, Telugu, and English). The Agricultural Extension Gateway (606) connects with state agricultural portals and district Krishi Vigyan Kendras (KVK) for telemetry synchronization.", space_after=12)

    # CLAIMS (WE CLAIM)
    add_p("CLAIMS", bold=True, size=11, space_after=4)
    add_p("We Claim:", bold=True, size=11, space_after=6)
    
    claims = [
        ("Claim 1 (Independent System Claim):", 
         "An automated in-situ field-level crop pathology surveillance and calibrated quantification apparatus comprising:\n"
         "an optical image ingestion unit configured to capture high-resolution RGB field canopy imagery;\n"
         "an adaptive grid dense patch partitioning unit configured to segment the captured field canopy imagery into coordinate-indexed spatial patches without downsampling micro-symptom details;\n"
         "a foundation vision encoder module comprising a pre-trained, frozen self-supervised vision transformer (DINOv2 ViT-B/14) configured to extract high-dimensional latent visual tokens from each spatial patch without requiring bounding box annotations;\n"
         "a topological spatial graph transformer module configured to model inter-patch pathology propagation across an 8-connectivity spatial adjacency graph;\n"
         "a temporal progression sequence transformer module configured to track multi-observation historical scans of a designated crop plot using a learnable CLS token to model disease progression trajectory;\n"
         "a multimodal cross-attention dynamic fusion engine configured to dynamically fuse visual queries with spatial, temporal, and environmental key-value embeddings into a unified latent diagnostic vector;\n"
         "a dual-head multi-task prediction engine configured to simultaneously compute categorical crop disease classification logits and a continuous bounded canopy severity percentage; and\n"
         "a multi-stage post-inference reliability pipeline configured to perform hybrid out-of-distribution (OOD) gating and two-stage probability calibration."),

        ("Claim 2 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the topological spatial graph transformer computes multi-head graph self-attention across 8-connected spatial grid neighbors to model lesion clustering gradients and physical field plot boundary constraints."),

        ("Claim 3 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the temporal progression sequence transformer models sequential biological symptom evolution over multi-temporal observation windows utilizing a learnable CLS token that encapsulates disease incubation velocity."),

        ("Claim 4 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the multimodal cross-attention dynamic fusion engine maps visual patch tokens as queries (Q) against spatial graph tokens and temporal sequence tokens as keys (K) and values (V) via scaled dot-product attention to generate a 256-dimensional fused latent representation."),

        ("Claim 5 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the dual-head multi-task prediction engine employs homoscedastic uncertainty loss balancing during joint training to simultaneously optimize categorical cross-entropy classification loss and smooth L1 continuous severity regression loss."),

        ("Claim 6 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the multi-stage post-inference reliability pipeline comprises a hybrid out-of-distribution (OOD) detector combining logit-space free energy scoring E(x; T) and latent feature space Mahalanobis distance scoring D_M(x) to identify and reject non-crop objects, weeds, and unlearned visual inputs."),

        ("Claim 7 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the multi-stage post-inference reliability pipeline comprises a two-stage probability calibration unit combining parametric logit temperature scaling and non-parametric isotonic regression to align output confidence scores with true empirical accuracy and minimize Expected Calibration Error (ECE) to approximately 1.18%."),

        ("Claim 8 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, further comprising an exponential moving average (EMA) temporal stabilizer configured to smooth predictive probabilities across sequential observation frames and suppress transient illumination noise."),

        ("Claim 9 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, further comprising an agronomic prescription engine configured to compute exact chemical active ingredient dilution volumes for standard 16-liter knapsack sprayers based on calibrated severity percentage and field acreage."),

        ("Claim 10 (Dependent Claim):", 
         "The apparatus as claimed in claim 9, wherein the agronomic prescription engine enforces Fungicide Resistance Action Committee (FRAC) mode-of-action chemical rotation schedules to prevent fungal pathogen resistance buildup."),

        ("Claim 11 (Dependent Claim):", 
         "The apparatus as claimed in claim 9, further comprising a multilingual synthetic voice advisory unit configured to synthesize step-by-step diagnostic and chemical application guidance in regional languages including Kannada, Hindi, Telugu, and English."),

        ("Claim 12 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the optical image ingestion unit comprises an optical quality assessor configured to reject blurred or corrupted captures based on a Laplacian variance sharpness threshold."),

        ("Claim 13 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, wherein the reliability pipeline enforces a safety gate that withholds disease classification and generates a graceful degradation notification when calibrated prediction confidence falls below an empirical safety threshold."),

        ("Claim 14 (Dependent Claim):", 
         "The apparatus as claimed in claim 1, further comprising an agricultural extension cloud gateway configured to synchronize calibrated pathology telemetry with district Krishi Vigyan Kendra (KVK) networks and state agricultural portals."),

        ("Claim 15 (Independent Method Claim):", 
         "An automated method for in-situ field-level crop pathology surveillance and calibrated agronomic prescription dispatch, the method comprising:\n"
         "ingesting high-resolution RGB field canopy imagery and decomposing the imagery into an adaptive grid of coordinate-indexed spatial patches;\n"
         "extracting high-dimensional latent visual tokens from each spatial patch via a frozen self-supervised foundation vision transformer (DINOv2 ViT-B/14);\n"
         "computing multi-head topological spatial graph attention across patch 8-connectivity neighbors and temporal progression attention across multi-observation historical scans;\n"
         "fusing visual, spatial, and temporal representations via cross-attention dynamic weighting to simultaneously predict categorical disease class and continuous canopy severity percentage;\n"
         "evaluating optical image sharpness, hybrid logit free energy, and latent Mahalanobis distance to reject out-of-distribution inputs;\n"
         "calibrating prediction probabilities via temperature scaling and isotonic regression to achieve Expected Calibration Error of approximately 1.18%; and\n"
         "generating exact 16-liter knapsack sprayer chemical tank dilution dosages, enforcing FRAC chemical rotation schedules, and synthesizing vernacular voice advisory.")
    ]
    
    for c_title, c_text in claims:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run_t = p.add_run(c_title + " ")
        run_t.bold = True
        run_t.font.name = 'Times New Roman'
        run_t.font.size = Pt(10.5)
        run_b = p.add_run(c_text)
        run_b.font.name = 'Times New Roman'
        run_b.font.size = Pt(10.5)

    # DATE AND SIGNATURE
    add_p("DATE AND SIGNATURE", bold=True, size=11, space_before=10, space_after=6)
    
    sig_table = doc.add_table(rows=7, cols=3)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    sig_headers = ["Date", "Inventors Name", "Signature"]
    for j, h in enumerate(sig_headers):
        cell = sig_table.cell(0, j)
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(10)
        
    inventors_sig = [
        ("17-08-2026", "Brunda R Gowda", ""),
        ("17-08-2026", "Krupanka R Paled", ""),
        ("17-08-2026", "Rithesh Balaji C M", ""),
        ("17-08-2026", "Lohith S", ""),
        ("17-08-2026", "Mr. Sandeep Telkar R", ""),
        ("17-08-2026", "Dr. Likewin Thomas", ""),
    ]
    
    for i, (dt, inv, sig) in enumerate(inventors_sig):
        row_cells = sig_table.rows[i+1].cells
        row_cells[0].text = dt
        row_cells[1].text = inv
        row_cells[2].text = sig
        for c in row_cells:
            c.paragraphs[0].runs[0].font.name = 'Times New Roman'
            c.paragraphs[0].runs[0].font.size = Pt(9.5)
            
    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # ABSTRACT
    add_p("ABSTRACT", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=6)
    add_p("The present invention discloses an automated in-situ field-level crop pathology surveillance apparatus and method that overcomes the limitations of conventional leaf classifiers through foundation vision representations, topological spatial graph reasoning, temporal sequence progression modeling, and rigorous post-inference probability calibration. The system utilizes a frozen self-supervised foundation vision transformer (DINOv2 ViT-B/14) coupled with adaptive grid dense patch decomposition to extract high-dimensional visual tokens from field canopy imagery without requiring bounding box annotations. A Cross-Attention Spatio-Temporal Fusion network processes dense tokens through an 8-connectivity multi-head Graph Transformer for inter-patch lesion contagion modeling and a learnable-CLS-token Temporal Transformer for multi-observation progression tracking. A cross-attention mechanism dynamically fuses visual queries with spatial, temporal, and environmental key-value pairs into a unified 256-dimensional latent representation. A dual-head prediction engine simultaneously outputs categorical disease classification and continuous canopy severity percentages. The architecture integrates a multi-stage reliability pipeline comprising logit free energy and Mahalanobis distance out-of-distribution (OOD) gating, temperature scaling, isotonic regression calibration (achieving Expected Calibration Error ECE = 1.18%), and exponential moving average stabilization. The system further incorporates an agronomic decision engine computing exact 16L knapsack sprayer chemical dosages, FRAC mode-of-action rotations, and regional vernacular voice guidance (Kannada, Hindi, Telugu, English).", space_after=6)
    add_p("Keywords: Foundation Vision Models, DINOv2, Precision Agriculture, Graph Transformer, Temporal Progression Transformer, Cross-Attention Fusion, Out-of-Distribution Gating, Probability Calibration, Knapsack Sprayer Dosage, Agronomic Decision Support.", italic=True, size=9.5)

    doc.save(os.path.join(OUTPUT_DIR, "Form 2_CompleteSpecifications.docx"))
    print("Saved Form 2_CompleteSpecifications.docx.")

create_form2_docx()

# ---------------------------------------------------------------------------
# 5. GENERATE DOMAIN PROGRAMS REFERENCE DOCX (BRAND-FREE)
# ---------------------------------------------------------------------------

def create_domain_programs_docx():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
        
    def add_p(text, bold=False, italic=False, size=10.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, space_before=0, line_spacing=1.15):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.line_spacing = line_spacing
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        return p

    add_p("DIGITAL AGRICULTURE AND CROP HEALTH MANAGEMENT FRAMEWORKS IN KARNATAKA AND INDIA", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=4)
    add_p("Technical & Statutory Alignment Report for Precision Agricultural Intelligence Platform", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=14)
    
    add_p("1. EXECUTIVE OVERVIEW", bold=True, size=11.5, space_after=4)
    add_p("This document provides a comprehensive regulatory and technical mapping between the disclosed In-Situ Crop Pathology Surveillance and Calibrated Quantification System and the digital agricultural frameworks established by the Government of Karnataka, the Ministry of Agriculture & Farmers Welfare (Government of India), and the Indian Council of Agricultural Research (ICAR). The platform is architected to seamlessly interface with statutory crop health reporting, crop insurance claim verification (PMFBY), digital land records (Bhoomi/FRUITS), and agricultural extension networks (Krishi Vigyan Kendras).", space_after=10)

    add_p("2. ALIGNMENT WITH KARNATAKA STATE AGRICULTURAL INITIATIVES", bold=True, size=11.5, space_after=4)
    add_p("A. Samrakshane Portal (Crop Insurance & Damage Assessment):")
    add_p("The Samrakshane portal serves as Karnataka's dedicated crop insurance decision system. The disclosed system's continuous severity regression head (providing 0-100% canopy damage quantification) and post-inference calibration pipeline (ECE = 1.18%) supply verifiable, tamper-evident crop loss metrics required for expedited Pradhan Mantri Fasal Bima Yojana (PMFBY) claim processing, mitigating subjective ground-truthing errors.")
    add_p("B. FRUITS (Farmer Registration and Unified Beneficiary Information System):")
    add_p("The platform integrates spatial coordinates and plot indices with FRUITS farmer IDs, enabling geo-tagged crop health tracking at individual cadastral survey numbers mapped via the Bhoomi land records database.")
    add_p("C. Raita Mitra Extension Hubs:")
    add_p("The platform's regional multilingual voice synthesis engine (Kannada native dialect support) and 16-liter knapsack sprayer dosage mathematics directly empower Raita Samparka Kendras (RSK) to distribute actionable agronomic advisories to smallholder farmers.", space_after=10)

    add_p("3. NATIONAL AGRICULTURAL FRAMEWORKS & STATUTORY COMPLIANCE", bold=True, size=11.5, space_after=4)
    add_p("A. ICAR Package of Practices & CIBRC Chemical Guidelines:")
    add_p("All therapeutic and prophylactic chemical recommendations generated by the system adhere to dosage limits approved by the Central Insecticides Board & Registration Committee (CIBRC) and the Indian Council of Agricultural Research (ICAR), enforcing pre-harvest intervals (PHI) and maximum residue limits (MRL).")
    add_p("B. Fungicide Resistance Action Committee (FRAC) Anti-Resistance Protocols:")
    add_p("The platform incorporates an automated mode-of-action tracking matrix to prevent repetitive application of single-site systemic fungicides (e.g., FRAC Group 3 triazoles, Group 11 strobilurins), automatically mandating rotation with multi-site contact protectants (e.g., FRAC Group M01 copper, Group M03 mancozeb).")
    add_p("C. Digital Agriculture Mission & AgriStack:")
    add_p("The system's modular API gateway conforms to Open Ag Data standards, ensuring zero-friction integration with India's emerging national AgriStack digital public infrastructure.", space_after=10)

    add_p("4. TECHNICAL SUMMARY & POLICY IMPACT", bold=True, size=11.5, space_after=4)
    add_p("By combining foundation vision models (DINOv2), spatial-temporal graph attention, rigorous probability calibration, and statutory dosage calculation, the platform addresses the primary bottleneck in digital agriculture: bridging the chasm between raw computer vision inference and trustworthy, legally compliant, field-level agronomic interventions.", space_after=12)

    doc.save(os.path.join(OUTPUT_DIR, "Digital Agriculture and Crop Health Management Programs in Karnataka and India.docx"))
    print("Saved Digital Agriculture and Crop Health Management Programs in Karnataka and India.docx.")

create_domain_programs_docx()

# ---------------------------------------------------------------------------
# 6. COPY TO AGRIPULSE SYSTEM DIR AND CREATE ALL ZIP ARCHIVES
# ---------------------------------------------------------------------------

legacy_dir = "AgriPulse System"
os.makedirs(legacy_dir, exist_ok=True)

# Copy all generated files to legacy_dir as well
for f in os.listdir(OUTPUT_DIR):
    s_path = os.path.join(OUTPUT_DIR, f)
    d_path = os.path.join(legacy_dir, f)
    if os.path.isfile(s_path):
        shutil.copy2(s_path, d_path)

def create_zip(zip_filename, source_dir, root_arcname):
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                fpath = os.path.join(root, file)
                rel_path = os.path.relpath(fpath, source_dir)
                arcname = os.path.join(root_arcname, rel_path)
                zf.write(fpath, arcname)
    print(f"Created archive: {zip_filename} ({os.path.getsize(zip_filename)} bytes)")

create_zip("Patent_Submission_Package.zip", OUTPUT_DIR, "Patent_Package")
create_zip("Crop_Disease_Intelligence_Patent_Package.zip", OUTPUT_DIR, "Crop_Pathology_Patent_Package")
create_zip("AgriPulse_Patent_Package.zip", OUTPUT_DIR, "Patent_Package")
create_zip("AgriPulse System.zip", OUTPUT_DIR, "Patent_Package")

print("\n--- ALL PATENT ASSETS GENERATED & PACKAGED SUCCESSFULLY ---")
