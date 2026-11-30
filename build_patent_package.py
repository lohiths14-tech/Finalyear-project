"""
AgriPulse 2.0 - Complete Indian Patent Application Package Generator
Generates Form 2 Complete Specifications DOCX, Figures DOCX, PlantUML diagrams,
PNG figures, Domain Programs DOCX, and creates the submission ZIP archive.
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
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUTPUT_DIR = "AgriPulse System"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. PLANTUML SOURCE FILES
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

package "AgriPulse 2.0: Field-Level Crop Disease Intelligence Platform (101)" {
    MODULE "Foundation Vision Encoder Module (102)" as FVE {
        :Ingest unstructured field imagery;
        :Extract 768-D foundation tokens via DINOv2;
        :Eliminate bounding box annotation needs;
    }

    MODULE "Adaptive Grid Dense Patch Module (103)" as AGP {
        :Partition field canopy into adaptive patches;
        :Generate patch coordinate spatial embeddings;
        :Dense patch-level anomaly feature extraction;
    }

    MODULE "Spatial Graph Transformer Module (104)" as SGT {
        :Construct 8-connectivity topological graph;
        :Model inter-patch spatial propagation;
        :Multi-head self-attention on spatial neighbors;
    }

    MODULE "Temporal Transformer Progression Module (105)" as TTP {
        :Track sequential multi-observation history;
        :Learnable CLS token trajectory modeling;
        :Dynamic disease incubation and spread rate;
    }

    MODULE "Cross-Attention Multi-Modal Fusion Engine (106)" as CFE {
        :Visual query against spatial/temporal key-values;
        :Dynamic multi-modal context aggregation;
        :Generate unified 256-D latent diagnostic vector;
    }

    MODULE "Dual-Head Prediction Engine (107)" as DHP {
        :10-Class disease categorical classification;
        :Continuous percentage severity regression;
        :Joint multi-task loss optimization;
    }

    MODULE "Calibrated Reliability & OOD Pipeline (108)" as CRO {
        :Hybrid Energy + Mahalanobis OOD detection;
        :Temperature scaling & isotonic probability calibration;
        :Exponential moving average temporal stabilization;
    }

    MODULE "Agronomic Decision & Multilingual Interface (109)" as ADM {
        :ICAR/CIBRC compliance & FRAC chemical rotation;
        :Knapsack sprayer dosage volume mathematics;
        :Multilingual voice output (Kannada/Hindi/Telugu/English);
    }

    FVE -down-> AGP : token stream
    AGP -down-> SGT : patch embeddings & topology
    AGP -down-> TTP : temporal sequence tokens
    SGT -right-> CFE : spatial graph representations
    TTP -left-> CFE : temporal sequence vectors
    CFE -down-> DHP : 256-D fused latent
    DHP -down-> CRO : raw logits & severity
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

package "Foundation Vision & Dense Patch Processing Subsystem (201)" {
    MODULE "Field Image Input Unit (202)" as FII {
        :Capture high-resolution field canopy photo;
        :Support smartphone, drone, or stationary camera;
        :Normalize RGB dimensions and color balance;
    }

    MODULE "Adaptive Grid Patch Partitioning Unit (203)" as AGP {
        :Dynamic sliding window / grid segmentation;
        :Generate overlapping field canopy patches;
        :Preserve micro-symptom spatial coordinates;
    }

    MODULE "Frozen DINOv2 ViT-B/14 Backbone (204)" as DINO {
        :Self-supervised vision foundation encoder;
        :Frozen pre-trained weights for zero drift;
        :Multi-scale receptive field representation;
    }

    MODULE "CLS & Patch Token Extractor (205)" as CTE {
        :Extract 768-dimensional global CLS token;
        :Extract dense spatial patch tokens (N x 768);
        :Encode background-invariant symptom features;
    }

    MODULE "Spatial Coordinate Position Embedder (206)" as SPE {
        :Assign 2D relative grid coordinate indices;
        :Inject spatial position sinusoidal encoding;
        :Retain topological spatial relationships;
    }

    MODULE "Dense Spatial Feature Matrix Unit (207)" as SFM {
        :Concatenate patch visual and coordinate tokens;
        :Form unified dense patch representation;
        :Feed to Spatial Graph and Temporal modules;
    }

    FII -down-> AGP : raw canopy image
    AGP -down-> DINO : partitioned image patches
    DINO -down-> CTE : foundation latent representations
    CTE -right-> SPE : patch token vectors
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

package "Spatial-Temporal Cross-Attention Fusion Engine (301)" {
    MODULE "Multi-Head Spatial Graph Transformer (302)" as SGT {
        :Build 8-connected grid neighborhood graph;
        :Multi-head graph self-attention;
        :Compute spatial lesion adjacency and spread;
    }

    MODULE "Temporal Sequence Progression Transformer (303)" as TST {
        :Receive temporal image sequence observations;
        :Learnable CLS token for disease trajectory;
        :Temporal self-attention across historical scans;
    }

    MODULE "Environmental Context Conditioning Unit (304)" as ECC {
        :Ingest real-time microclimate and weather;
        :Extract thermal, humidity, and rainfall vectors;
        :Condition disease progression dynamics;
    }

    MODULE "Cross-Attention Query-Key-Value Fusion Unit (305)" as CAU {
        :Visual patch tokens as Query (Q);
        :Spatial and temporal tokens as Key-Value (K, V);
        :Dynamic cross-attention weighting and fusion;
    }

    MODULE "Unified Latent Diagnostic Representation Unit (306)" as ULD {
        :Project multi-modal cross-attention output;
        :Generate compact 256-D fused latent embedding;
        :Transmit to dual-head prediction engine;
    }

    SGT -down-> CAU : spatial structural keys/values
    TST -down-> CAU : temporal progression keys/values
    ECC -right-> CAU : environmental context vectors
    CAU -down-> ULD : cross-attended diagnostic features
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

package "Dual-Head Multi-Task Prediction & Quantification System (401)" {
    MODULE "Latent Embedding Intake & Normalization Unit (402)" as LER {
        :Ingest 256-D fused cross-attention embedding;
        :Apply Layer Normalization and Dropout;
        :Split into specialized representation pathways;
    }

    MODULE "10-Class Disease Classification Head (403)" as DCH {
        :Multi-layer perceptron (MLP) classification sub-network;
        :Compute logits for 10 paddy/crop disease classes;
        :Softmax probability distribution generation;
    }

    MODULE "Continuous Severity Estimation Head (404)" as SEH {
        :Multi-layer perceptron (MLP) regression sub-network;
        :Continuous bounded sigmoid non-linear activation;
        :Quantify visual canopy infection severity percentage;
    }

    MODULE "Multi-Task Joint Loss Optimization Unit (405)" as MTO {
        :Cross-Entropy classification loss computation;
        :Smooth L1 continuous severity regression loss;
        :Dynamic uncertainty weighting loss balancer;
    }

    MODULE "Diagnostic Logits & Severity Output Formatter (406)" as DLO {
        :Package joint disease class and severity scores;
        :Forward to safety and reliability calibration pipeline;
    }

    LER -down-> DCH : normalized classification features
    LER -down-> SEH : normalized severity features
    DCH -down-> MTO : classification loss gradients
    SEH -down-> MTO : regression loss gradients
    DCH -right-> DLO : raw categorical logits
    SEH -left-> DLO : continuous severity estimate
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

package "Multi-Stage Reliability, Calibration & OOD Pipeline (501)" {
    MODULE "Image Quality & Blur Assessment Unit (502)" as IQA {
        :Laplacian variance blur detection;
        :Brightness and contrast integrity check;
        :Filter degraded or unreadable camera captures;
    }

    MODULE "Hybrid OOD Detection Unit (503)" as HOD {
        :Logit-space free energy score E(x; T) computation;
        :Latent feature Mahalanobis distance scoring;
        :Flag and reject non-crop and out-of-domain inputs;
    }

    MODULE "Temperature Scaling & Isotonic Calibrator (504)" as TIK {
        :Parametric logit temperature optimization (T);
        :Non-parametric piecewise isotonic regression;
        :Reduce Expected Calibration Error (ECE) to ~1.18%;
    }

    MODULE "EMA Temporal Diagnostic Stabilizer (505)" as EMA {
        :Exponential moving average across sequential frames;
        :Suppress transient classification flicker;
        :Enforce temporally coherent diagnostic state;
    }

    MODULE "Reliability Safety Gate & Rejection Unit (506)" as RSG {
        :Threshold verification against calibrated confidence;
        :Enforce 'Refuse to Guess' on low confidence/OOD;
        :Generate graceful degradation alerts;
    }

    MODULE "Calibrated Diagnostic Dispatcher (507)" as CDD {
        :Dispatch validated disease class, severity, and confidence;
        :Supply trusted data to agronomic decision engine;
    }

    IQA -down-> HOD : validated quality frame
    HOD -down-> TIK : in-distribution filtered logits
    TIK -down-> EMA : calibrated probability distribution
    EMA -down-> RSG : smoothed diagnostic trajectory
    RSG -down-> CDD : certified trustworthy diagnostic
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

package "Agronomic Decision Support & Extension Integration Interface (601)" {
    MODULE "Verified Diagnostic & Severity Ingestion Unit (602)" as VDI {
        :Ingest calibrated disease class, severity %, and field coords;
        :Validate observation authenticity and metadata;
    }

    MODULE "ICAR/CIBRC Agronomic Protocol Engine (603)" as IPE {
        :Map disease and crop stage to approved package of practices;
        :Verify registered active ingredients and chemical safety;
    }

    MODULE "Knapsack Sprayer Dosage Calculator (604)" as KDC {
        :Compute exact spray volume for 16L knapsack tanks;
        :Calculate concentration per liter and chemical per acre;
        :Prevent dangerous over-application and runoff waste;
    }

    MODULE "FRAC Anti-Resistance Rotation Manager (605)" as FRM {
        :Track Fungicide Resistance Action Committee (FRAC) codes;
        :Enforce rotational use across distinct biochemical modes;
        :Prevent fungal pathogen resistance development;
    }

    MODULE "Multilingual Voice Synthesis Engine (606)" as MVE {
        :Translate recommendations into regional vernaculars;
        :Text-to-speech audio guidance in Kannada, Hindi, Telugu, English;
        :Accessible interface for semi-literate rural farmers;
    }

    MODULE "Digital Agriculture Extension Portals Connector (607)" as DAE {
        :API integration with Karnataka Raita Mitra & Samrakshane;
        :Bhoomi land records and K-GIS spatial plot mapping;
        :Automated disease outbreak escalation to district KVKs;
    }

    VDI -down-> IPE : validated diagnosis
    IPE -down-> KDC : approved chemical recommendations
    IPE -down-> FRM : active ingredient FRAC validation
    KDC -right-> MVE : dosage volume & instructions
    FRM -down-> MVE : chemical rotation schedule
    VDI -right-> DAE : geo-tagged field outbreak reports
}
@enduml
"""

plantuml_dict = {
    "Fig 1.txt": fig1_uml,
    "Fig 2.txt": fig2_uml,
    "Fig 3.txt": fig3_uml,
    "Fig 4.txt": fig4_uml,
    "Fig 5.txt": fig5_uml,
    "Fig 6.txt": fig6_uml,
}

for fname, content in plantuml_dict.items():
    with open(os.path.join(OUTPUT_DIR, fname), "w", encoding="utf-8") as f:
        f.write(content)
print("Saved PlantUML text files.")

# ---------------------------------------------------------------------------
# 2. GENERATE PATENT-STANDARD DIAGRAM PNG FIGURES
# ---------------------------------------------------------------------------

def draw_patent_box(ax, x, y, w, h, title, items, title_fontsize=9.5, item_fontsize=8):
    # Outer box
    rect_out = patches.Rectangle((x, y), w, h, linewidth=1.5, edgecolor='black', facecolor='white', zorder=2)
    # Inner double border
    pad = 0.008
    rect_in = patches.Rectangle((x+pad, y+pad), w-2*pad, h-2*pad, linewidth=0.75, edgecolor='black', facecolor='#FDFDFD', zorder=3)
    ax.add_patch(rect_out)
    ax.add_patch(rect_in)
    
    # Title
    ax.text(x + w/2, y + h - 0.035, title, fontsize=title_fontsize, fontweight='bold', ha='center', va='top', zorder=4, color='black')
    
    # Divider line under title
    ax.plot([x + 0.015, x + w - 0.015], [y + h - 0.07, y + h - 0.07], color='black', linewidth=0.75, zorder=4)
    
    # Bullet points
    y_text = y + h - 0.105
    for item in items:
        ax.text(x + 0.02, y_text, f"• {item}", fontsize=item_fontsize, ha='left', va='top', zorder=4, color='#1A1A1A', wrap=True)
        y_text -= 0.055

def create_fig1():
    fig, ax = plt.subplots(figsize=(11, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    # Outer frame
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "AgriPulse 2.0: Field-Level Crop Disease Intelligence Platform (101)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    # Row 1 (Top): Foundation Vision (102) -> Adaptive Grid (103)
    draw_patent_box(ax, 0.04, 0.69, 0.43, 0.23, "Foundation Vision Encoder (102)", 
                    ["Ingest field canopy imagery", "Extract 768-D DINOv2 ViT-B/14 tokens", "Eliminate manual bounding box needs"])
    
    draw_patent_box(ax, 0.53, 0.69, 0.43, 0.23, "Adaptive Grid Dense Patch Module (103)", 
                    ["Partition field canopy into adaptive patches", "Generate patch coordinate spatial embeddings", "Dense patch-level anomaly feature extraction"])
    
    # Row 2 (Middle-Upper): Spatial Graph (104) & Temporal Transformer (105)
    draw_patent_box(ax, 0.04, 0.40, 0.43, 0.24, "Spatial Graph Transformer Module (104)", 
                    ["Construct 8-connected topological graph", "Model inter-patch spatial disease spread", "Multi-head spatial self-attention"])
    
    draw_patent_box(ax, 0.53, 0.40, 0.43, 0.24, "Temporal Transformer Progression (105)", 
                    ["Track multi-observation temporal sequence", "Learnable CLS token trajectory modeling", "Dynamic disease incubation rate tracking"])
    
    # Row 3 (Middle-Lower): Cross-Attention Fusion (106)
    draw_patent_box(ax, 0.18, 0.24, 0.64, 0.13, "Cross-Attention Multi-Modal Fusion Engine (106)", 
                    ["Visual query against spatial/temporal key-values", "Generate unified 256-D latent diagnostic vector"])
    
    # Row 4 (Bottom): Dual Head (107) -> Calibrated Reliability (108) -> Agronomic Interface (109)
    draw_patent_box(ax, 0.03, 0.04, 0.30, 0.17, "Dual-Head Predictor (107)", 
                    ["10-Class disease classification", "Continuous severity regression %", "Joint multi-task loss balance"], title_fontsize=8.5, item_fontsize=7.2)
    
    draw_patent_box(ax, 0.35, 0.04, 0.30, 0.17, "Calibrated Reliability (108)", 
                    ["Hybrid Energy + Mahalanobis OOD", "Isotonic + temperature calibration", "EMA temporal stabilization"], title_fontsize=8.5, item_fontsize=7.2)
    
    draw_patent_box(ax, 0.67, 0.04, 0.30, 0.17, "Agronomic & Voice (109)", 
                    ["ICAR/CIBRC & FRAC anti-resistance", "16L knapsack sprayer dosage math", "Multilingual voice guidance"], title_fontsize=8.5, item_fontsize=7.2)
    
    # Arrows
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.80), xytext=(0.47, 0.80), arrowprops=arrow_props)
    ax.annotate("", xy=(0.25, 0.64), xytext=(0.60, 0.69), arrowprops=arrow_props)
    ax.annotate("", xy=(0.75, 0.64), xytext=(0.80, 0.69), arrowprops=arrow_props)
    ax.annotate("", xy=(0.35, 0.37), xytext=(0.25, 0.40), arrowprops=arrow_props)
    ax.annotate("", xy=(0.65, 0.37), xytext=(0.75, 0.40), arrowprops=arrow_props)
    ax.annotate("", xy=(0.18, 0.21), xytext=(0.30, 0.24), arrowprops=arrow_props)
    ax.annotate("", xy=(0.35, 0.12), xytext=(0.33, 0.12), arrowprops=arrow_props)
    ax.annotate("", xy=(0.67, 0.12), xytext=(0.65, 0.12), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 1.png"), dpi=300, bbox_inches='tight')
    plt.savefig(os.path.join(OUTPUT_DIR, "new-Fig1.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig2():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Foundation Vision & Dense Patch Processing Subsystem (201)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    draw_patent_box(ax, 0.25, 0.76, 0.50, 0.17, "Field Image Input Unit (202)", 
                    ["Capture high-resolution field canopy photo", "Support smartphone, drone, or stationary camera", "Normalize RGB dimensions and illumination"])
    
    draw_patent_box(ax, 0.25, 0.52, 0.50, 0.18, "Adaptive Grid Partitioning Unit (203)", 
                    ["Dynamic sliding window / grid segmentation", "Generate overlapping field canopy patches", "Preserve micro-symptom spatial coordinates"])
    
    draw_patent_box(ax, 0.05, 0.27, 0.42, 0.19, "Frozen DINOv2 ViT-B/14 (204)", 
                    ["Self-supervised vision foundation encoder", "Frozen pre-trained weights for zero drift", "Multi-scale receptive field extraction"])
    
    draw_patent_box(ax, 0.53, 0.27, 0.42, 0.19, "CLS & Patch Token Extractor (205)", 
                    ["Extract 768-D global CLS token", "Extract dense spatial patch tokens (N x 768)", "Background-invariant feature representation"])
    
    draw_patent_box(ax, 0.05, 0.04, 0.42, 0.18, "Coordinate Position Embedder (206)", 
                    ["Assign 2D relative grid coordinate indices", "Inject sinusoidal position encoding", "Preserve field topological relationships"])
    
    draw_patent_box(ax, 0.53, 0.04, 0.42, 0.18, "Dense Spatial Feature Matrix (207)", 
                    ["Concatenate patch visual and coordinate tokens", "Form unified dense patch representation tensor", "Feed to Spatial Graph & Temporal modules"])
    
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.50, 0.70), xytext=(0.50, 0.76), arrowprops=arrow_props)
    ax.annotate("", xy=(0.26, 0.46), xytext=(0.38, 0.52), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.36), xytext=(0.47, 0.36), arrowprops=arrow_props)
    ax.annotate("", xy=(0.26, 0.22), xytext=(0.26, 0.27), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.13), xytext=(0.47, 0.13), arrowprops=arrow_props)
    ax.annotate("", xy=(0.74, 0.22), xytext=(0.74, 0.27), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 2.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig3():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Spatial-Temporal Cross-Attention Fusion Engine (301)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.65, 0.43, 0.26, "Multi-Head Spatial Graph Transformer (302)", 
                    ["Build 8-connected grid neighborhood graph", "Multi-head graph self-attention layers", "Compute spatial lesion adjacency and spread", "Encode plot boundary barrier constraints"])
    
    draw_patent_box(ax, 0.53, 0.65, 0.43, 0.26, "Temporal Progression Transformer (303)", 
                    ["Receive temporal image sequence observations", "Learnable CLS token for disease trajectory", "Temporal self-attention across historical scans", "Dynamic symptom growth rate modeling"])
    
    draw_patent_box(ax, 0.15, 0.42, 0.70, 0.18, "Environmental Context Conditioning Unit (304)", 
                    ["Ingest real-time microclimate and weather sensor data", "Extract thermal, humidity, and leaf-wetness vectors", "Condition disease incubation thresholds and growth rate"])
    
    draw_patent_box(ax, 0.10, 0.20, 0.80, 0.18, "Cross-Attention Query-Key-Value Fusion Unit (305)", 
                    ["Visual patch tokens as Query (Q) vectors", "Spatial, temporal, and weather tokens as Key-Value (K, V)", "Dynamic cross-attention multi-modal feature weighting"])
    
    draw_patent_box(ax, 0.20, 0.03, 0.60, 0.14, "Unified Latent Diagnostic Representation (306)", 
                    ["Project multi-modal cross-attention output", "Generate compact 256-D fused latent diagnostic embedding", "Transmit to dual-head prediction engine"])
    
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.30, 0.38), xytext=(0.25, 0.65), arrowprops=arrow_props)
    ax.annotate("", xy=(0.70, 0.38), xytext=(0.75, 0.65), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.38), xytext=(0.50, 0.42), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.17), xytext=(0.50, 0.20), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 3.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig4():
    fig, ax = plt.subplots(figsize=(10, 8), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Dual-Head Multi-Task Prediction & Quantification System (401)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    draw_patent_box(ax, 0.25, 0.77, 0.50, 0.16, "Latent Embedding Intake Unit (402)", 
                    ["Ingest 256-D fused cross-attention embedding", "Apply Layer Normalization and Dropout", "Split into dual task-specific heads"])
    
    draw_patent_box(ax, 0.04, 0.47, 0.43, 0.23, "10-Class Classification Head (403)", 
                    ["Multi-layer perceptron (MLP) classification network", "Compute logits for 10 paddy/crop disease classes", "Generate softmax probability distribution"])
    
    draw_patent_box(ax, 0.53, 0.47, 0.43, 0.23, "Continuous Severity Regression Head (404)", 
                    ["Multi-layer perceptron (MLP) regression network", "Continuous bounded sigmoid activation", "Quantify visual canopy infection severity %"])
    
    draw_patent_box(ax, 0.15, 0.23, 0.70, 0.19, "Multi-Task Joint Loss Optimization Unit (405)", 
                    ["Cross-Entropy categorical classification loss", "Smooth L1 continuous severity regression loss", "Homoscedastic uncertainty weighting loss balancer"])
    
    draw_patent_box(ax, 0.18, 0.03, 0.64, 0.16, "Diagnostic Logits & Severity Formatter (406)", 
                    ["Package joint disease class and continuous severity scores", "Forward to multi-stage safety and calibration pipeline"])
    
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.25, 0.70), xytext=(0.40, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.75, 0.70), xytext=(0.60, 0.77), arrowprops=arrow_props)
    ax.annotate("", xy=(0.30, 0.42), xytext=(0.25, 0.47), arrowprops=arrow_props)
    ax.annotate("", xy=(0.70, 0.42), xytext=(0.75, 0.47), arrowprops=arrow_props)
    ax.annotate("", xy=(0.50, 0.19), xytext=(0.50, 0.23), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 4.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig5():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Multi-Stage Reliability, Calibration & OOD Pipeline (501)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    draw_patent_box(ax, 0.04, 0.70, 0.43, 0.23, "Image Quality Assessment (502)", 
                    ["Laplacian variance blur detection", "Brightness and contrast integrity check", "Reject degraded or corrupted captures"])
    
    draw_patent_box(ax, 0.53, 0.70, 0.43, 0.23, "Hybrid OOD Detection Unit (503)", 
                    ["Logit-space free energy E(x; T) scoring", "Latent space Mahalanobis distance scoring", "Detect & reject non-crop / non-target objects"])
    
    draw_patent_box(ax, 0.04, 0.38, 0.43, 0.25, "Calibration & Isotonic Unit (504)", 
                    ["Parametric logit temperature scaling (T)", "Non-parametric isotonic regression mapping", "Reduce Expected Calibration Error to ~1.18%", "Align predicted probability with true accuracy"])
    
    draw_patent_box(ax, 0.53, 0.38, 0.43, 0.25, "EMA Temporal Stabilizer (505)", 
                    ["Exponential moving average across frames", "Suppress transient classification flicker", "Enforce temporal state consistency", "Mitigate lighting variation noise"])
    
    draw_patent_box(ax, 0.04, 0.05, 0.43, 0.25, "Reliability Safety Gate (506)", 
                    ["Confidence threshold verification", "Enforce 'Refuse to Guess' rule", "Suppress low-confidence predictions", "Generate graceful degradation notifications"])
    
    draw_patent_box(ax, 0.53, 0.05, 0.43, 0.25, "Calibrated Dispatcher (507)", 
                    ["Package calibrated disease diagnosis", "Verified continuous severity percentage", "Output certified trustworthy diagnostic", "Transmit to Agronomic Decision Engine"])
    
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.53, 0.81), xytext=(0.47, 0.81), arrowprops=arrow_props)
    ax.annotate("", xy=(0.25, 0.63), xytext=(0.75, 0.70), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.50), xytext=(0.47, 0.50), arrowprops=arrow_props)
    ax.annotate("", xy=(0.25, 0.30), xytext=(0.75, 0.38), arrowprops=arrow_props)
    ax.annotate("", xy=(0.53, 0.17), xytext=(0.47, 0.17), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 5.png"), dpi=300, bbox_inches='tight')
    plt.close()

def create_fig6():
    fig, ax = plt.subplots(figsize=(10, 8.5), dpi=300)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    
    frame = patches.Rectangle((0.01, 0.01), 0.98, 0.98, linewidth=2, edgecolor='black', facecolor='#FAFAFA', zorder=1)
    ax.add_patch(frame)
    ax.text(0.5, 0.965, "Agronomic Decision Support & Extension Integration Interface (601)", 
            fontsize=12, fontweight='bold', ha='center', va='center', color='black', zorder=4)
    
    draw_patent_box(ax, 0.25, 0.78, 0.50, 0.16, "Diagnostic Ingestion Unit (602)", 
                    ["Ingest calibrated disease, severity, and plot GPS", "Validate observation authenticity and metadata"])
    
    draw_patent_box(ax, 0.04, 0.49, 0.43, 0.24, "ICAR/CIBRC Protocol Engine (603)", 
                    ["Package of practices compliance mapping", "Verify registered active ingredients", "Validate crop safety and harvest intervals"])
    
    draw_patent_box(ax, 0.53, 0.49, 0.43, 0.24, "Knapsack Dosage Calculator (604)", 
                    ["Exact volume math for 16L knapsack tanks", "Calculate active ingredient dilution rate", "Prevent runoff waste and crop phytotoxicity"])
    
    draw_patent_box(ax, 0.04, 0.20, 0.43, 0.24, "FRAC Resistance Manager (605)", 
                    ["Track Fungicide Resistance Action Committee codes", "Enforce rotational chemical mode-of-action", "Prevent fungal pathogen resistance buildup"])
    
    draw_patent_box(ax, 0.53, 0.20, 0.43, 0.24, "Multilingual Voice Synthesizer (606)", 
                    ["Translate advisory to Kannada, Hindi, Telugu, English", "Text-to-speech audio for semi-literate farmers", "Provide step-by-step spray instructions"])
    
    draw_patent_box(ax, 0.15, 0.02, 0.70, 0.15, "Digital Extension Portals Connector (607)", 
                    ["API integration with Karnataka Raita Mitra & Samrakshane", "Bhoomi land records & K-GIS spatial plot mapping", "Automated disease outbreak escalation to district KVKs"])
    
    arrow_props = dict(arrowstyle="->", lw=1.5, color='black', shrinkA=3, shrinkB=3)
    ax.annotate("", xy=(0.25, 0.73), xytext=(0.40, 0.78), arrowprops=arrow_props)
    ax.annotate("", xy=(0.75, 0.73), xytext=(0.60, 0.78), arrowprops=arrow_props)
    ax.annotate("", xy=(0.25, 0.44), xytext=(0.25, 0.49), arrowprops=arrow_props)
    ax.annotate("", xy=(0.75, 0.44), xytext=(0.75, 0.49), arrowprops=arrow_props)
    ax.annotate("", xy=(0.40, 0.17), xytext=(0.25, 0.20), arrowprops=arrow_props)
    ax.annotate("", xy=(0.60, 0.17), xytext=(0.75, 0.20), arrowprops=arrow_props)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "Fig 6.png"), dpi=300, bbox_inches='tight')
    plt.close()

create_fig1()
create_fig2()
create_fig3()
create_fig4()
create_fig5()
create_fig6()
print("Saved all 6 figure images.")

# ---------------------------------------------------------------------------
# 3. GENERATE FIGURES.DOCX
# ---------------------------------------------------------------------------

def create_figures_docx():
    doc = docx.Document()
    
    # Page setup - Standard 1 inch margins
    sections = doc.sections
    for s in sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
    
    figures_info = [
        ("Fig. 1: Field-Level Crop Disease Intelligence Platform", "Fig 1.png"),
        ("Fig. 2: Foundation Vision & Dense Patch Processing Subsystem", "Fig 2.png"),
        ("Fig. 3: Spatial-Temporal Cross-Attention Fusion Engine", "Fig 3.png"),
        ("Fig. 4: Dual-Head Multi-Task Prediction & Quantification System", "Fig 4.png"),
        ("Fig. 5: Multi-Stage Reliability, Calibration & OOD Pipeline", "Fig 5.png"),
        ("Fig. 6: Agronomic Decision Support & Extension Integration Interface", "Fig 6.png"),
    ]
    
    for i, (title, img_name) in enumerate(figures_info):
        p_title = doc.add_paragraph()
        p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_title.add_run(title)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        
        img_path = os.path.join(OUTPUT_DIR, img_name)
        if os.path.exists(img_path):
            doc.add_picture(img_path, width=Inches(6.2))
            p_img = doc.paragraphs[-1]
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        if i < len(figures_info) - 1:
            doc.add_page_break()
            
    doc.save(os.path.join(OUTPUT_DIR, "Figures.docx"))
    print("Saved Figures.docx.")

create_figures_docx()

# ---------------------------------------------------------------------------
# 4. GENERATE FORM 2 COMPLETE SPECIFICATIONS DOCX
# ---------------------------------------------------------------------------

def create_form2_docx():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
        
    def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_after=6):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        return p

    # FORM 2 Header
    add_p("FORM 2", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=2)
    add_p("THE PATENTS ACT, 1970", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=2)
    add_p("(39 of 1970)", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=2)
    add_p("&", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=2)
    add_p("The Patent Rules, 2003", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, space_after=2)
    add_p("COMPLETE SPECIFICATION", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=13, space_after=2)
    add_p("(See sections 10 & rule 13)", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=10, space_after=12)

    # 1. TITLE OF THE INVENTION
    add_p("1. TITLE OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("DEVELOPMENT OF A MULTIMODAL FOUNDATION VISION AND SPATIO-TEMPORAL CROSS-ATTENTION SYSTEM WITH DENSE PATCH ANALYSIS AND CALIBRATED OUT-OF-DISTRIBUTION RELIABILITY FOR FIELD-LEVEL CROP HEALTH AND DISEASE INTELLIGENCE", bold=True, size=11, space_after=12)

    # 2. APPLICANT(S)
    add_p("2. APPLICANT (S)", bold=True, size=11, space_after=6)
    
    table = doc.add_table(rows=7, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    headers = ["NAME", "NATIONALITY", "ADDRESS"]
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = h
        cell.paragraphs[0].runs[0].font.bold = True
        cell.paragraphs[0].runs[0].font.name = 'Times New Roman'
        cell.paragraphs[0].runs[0].font.size = Pt(10)
        
    applicants_data = [
        ("PES Institute of Technology & Management", "Indian", "Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Brunda R Gowda", "Indian", "Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Krupanka R Paled", "Indian", "Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Rithesh Balaji C M", "Indian", "Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Lohith S", "Indian", "Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Mr. Sandeep Telkar R", "Indian", "Assistant Professor, Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
        ("Dr. Likewin Thomas", "Indian", "Professor & Head, Department of AI & ML, PESITM, Sagar Road, NH 206, Shivamogga, Karnataka, India - 577204"),
    ]
    
    # Adjust table size
    for i, row_data in enumerate(applicants_data):
        row_cells = table.rows[i].cells if i == 0 else table.add_row().cells
        if i == 0:
            row_cells = table.rows[1].cells
        for j, val in enumerate(row_data):
            row_cells[j].text = val
            row_cells[j].paragraphs[0].runs[0].font.name = 'Times New Roman'
            row_cells[j].paragraphs[0].runs[0].font.size = Pt(9.5)
            
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # 3. PREAMBLE TO THE DESCRIPTION
    add_p("3. PREAMBLE TO THE DESCRIPTION", bold=True, size=11, space_after=4)
    add_p("The following specification particularly describes the invention and the manner in which it is to be performed.", italic=True, size=11, space_after=12)

    # 4. COMPLETE SPECIFICATION
    add_p("4. COMPLETE SPECIFICATION", bold=True, size=11, space_after=6)
    add_p("DEVELOPMENT OF A MULTIMODAL FOUNDATION VISION AND SPATIO-TEMPORAL CROSS-ATTENTION SYSTEM WITH DENSE PATCH ANALYSIS AND CALIBRATED OUT-OF-DISTRIBUTION RELIABILITY FOR FIELD-LEVEL CROP HEALTH AND DISEASE INTELLIGENCE", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=12)

    # TECHNICAL FIELD
    add_p("TECHNICAL FIELD", bold=True, size=11, space_after=4)
    add_p("[0001] The present invention pertains to the technical field of artificial intelligence, computer vision, and precision agricultural informatics. More particularly, the invention relates to an end-to-end multimodal field-level crop disease intelligence and diagnostic system that integrates a frozen foundation vision transformer encoder, adaptive grid-based dense patch spatial analysis, graph transformer-based spatial disease modeling, temporal progression transformer modeling, dynamic cross-attention fusion, joint disease classification and continuous severity estimation, post-inference reliability calibration and out-of-distribution (OOD) gating, an ICAR/CIBRC-compliant agronomic decision engine with knapsack sprayer dosage mathematics and FRAC anti-resistance rotation, and a multilingual voice-assisted field extension interface.")
    add_p("[0002] Key architectural components and subsystems of the present invention include:")
    add_p("Foundation Vision Encoder Module: Utilizes a frozen DINOv2 foundation vision transformer (ViT-B/14) that generates rich 768-dimensional visual token representations directly from unstructured field canopy imagery, eliminating the need for expensive manual bounding-box annotations.")
    add_p("Adaptive Grid Dense Patch Analysis Module: Partitions field scenes into adaptive coordinate-aware patches, capturing micro-symptom spatial patterns while retaining topological plot boundaries.")
    add_p("Spatial Graph Transformer Module: Employs an 8-connectivity topological adjacency graph across dense patches with multi-head self-attention to model lesion propagation and spatial clustering dynamics across crop canopies.")
    add_p("Temporal Progression Transformer Module: Tracks multi-observation image sequences using a learnable CLS token to model disease trajectory, incubation velocity, and temporal infection progression over time.")
    add_p("Cross-Attention Multi-Modal Fusion Engine: Fuses visual query representations with spatial and temporal key-value embeddings, dynamically weighting structural and sequential features into a compact 256-dimensional diagnostic latent vector.")
    add_p("Dual-Head Multi-Task Prediction Engine: Simultaneously computes categorical disease logits across 10 distinct crop disease classes and outputs a continuous bounded canopy severity percentage.")
    add_p("Multi-Stage Reliability, Calibration & OOD Safety Pipeline: Fortified by logit-space energy scoring and latent Mahalanobis distance OOD gating, temperature scaling, non-parametric isotonic regression calibration, and exponential moving average (EMA) temporal stabilization.")
    add_p("Agronomic Decision Support & Multilingual Extension Interface: Computes exact 16L knapsack sprayer dilution volumes, manages Fungicide Resistance Action Committee (FRAC) chemical mode-of-action rotations, and synthesizes speech guidance in regional languages (Kannada, Hindi, Telugu, and English).", space_after=12)

    # BACKGROUND OF THE INVENTION
    add_p("BACKGROUND OF THE INVENTION & PRIOR ART", bold=True, size=11, space_after=4)
    add_p("[0003] Crop diseases and biotic stressors are responsible for 20% to 40% of global agricultural yield losses annually, causing economic damage exceeding USD 220 billion. In developing agrarian economies like India, timely and accurate field-level crop disease identification is critical for rural livelihoods and national food security.")
    add_p("[0004] Conventional deep learning approaches for crop disease identification suffer from severe fundamental limitations when transitioned from benchmark laboratory datasets to real unstructured farming environments:")
    add_p("1. Spatial Blindness: Standard convolutional neural networks (CNNs) analyze single isolated leaves in isolation and cannot model spatial infection gradients, neighbor plot transmission, or canopy-wide distribution patterns.")
    add_p("2. Temporal Isolation: Single-snapshot classifiers cannot observe temporal symptom progression or distinguish between rapid early-stage fungal outbreaks and late-stage necrotic lesions.")
    add_p("3. Overconfidence and Miscalibration: State-of-the-art vision models suffer from extreme overconfidence, frequently outputting >95% confidence on blurred images, weed clutter, non-crop objects, or out-of-distribution inputs.")
    add_p("4. Lack of Actionable Agronomic Guidance: Existing diagnostic tools merely display a disease name without actionable ICAR-compliant chemical dosage calculations, tank-mix dilution volume mathematics, or anti-resistance chemical rotation schedules.")
    add_p("[0005] Consequently, there is an urgent need for an integrated, scientifically sound, calibrated, and field-grade agricultural intelligence platform that provides reliable disease identification, precise continuous severity estimation, out-of-distribution rejection, and actionable agronomic guidance.", space_after=12)

    # OBJECTS OF THE INVENTION
    add_p("OBJECTS OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("[0006] The primary object of the present invention is to provide a multimodal foundation vision transformer and spatial-temporal cross-attention architecture with adaptive grid dense patch analysis that achieves robust, field-level crop disease intelligence without requiring manual bounding-box annotations.")
    add_p("[0007] Another object of the present invention is to provide a multi-head spatial graph transformer and temporal progression transformer network that models both spatial disease propagation across canopy topologies and temporal symptom progression across multi-day observation sequences.")
    add_p("[0008] Another object of the present invention is to provide a multi-stage reliability pipeline combining hybrid energy + Mahalanobis OOD detection, temperature scaling, and isotonic regression calibration that reduces Expected Calibration Error (ECE) to ~1.18% and rejects non-crop or unreadable inputs.")
    add_p("[0009] Yet another object of the present invention is to provide an ICAR/CIBRC-compliant agronomic decision support engine that calculates exact knapsack sprayer tank dosages, manages FRAC chemical rotation schedules, and delivers voice advisory in regional vernacular languages.", space_after=12)

    # SUMMARY OF THE INVENTION
    add_p("SUMMARY OF THE INVENTION", bold=True, size=11, space_after=4)
    add_p("[0010] In accordance with the present invention, an end-to-end Field-Level Crop Disease Intelligence Platform is provided comprising a frozen DINOv2 ViT-B/14 foundation vision encoder, an adaptive grid dense patch analyzer, a spatial graph transformer, a temporal sequence transformer with learnable CLS token, a cross-attention fusion unit, a dual-head classification and severity regression network, a multi-stage calibration and OOD safety pipeline, and an ICAR/CIBRC agronomic decision engine.")
    add_p("[0011] The system partitions unstructured canopy imagery into adaptive coordinate-indexed patches, extracts 768-dimensional latent representations, models spatial neighborhood spread via graph attention over 8-connected topologies, and captures symptom progression over historical scans. The cross-attention fusion module dynamically fuses multi-modal signals into a 256-D latent vector, feeding dual prediction heads for joint disease identification and continuous severity quantification. The post-inference reliability module enforces an empirical 'refuse to guess' safety mechanism on out-of-distribution or uncertain inputs.", space_after=12)

    # BRIEF DESCRIPTION OF DRAWINGS
    add_p("BRIEF DESCRIPTION OF THE DRAWINGS", bold=True, size=11, space_after=4)
    add_p("Fig. 1: Overall System Architecture of AgriPulse 2.0 Field-Level Crop Disease Intelligence Platform.")
    add_p("Fig. 2: Foundation Vision & Dense Patch Processing Subsystem.")
    add_p("Fig. 3: Spatial-Temporal Cross-Attention Fusion Engine.")
    add_p("Fig. 4: Dual-Head Multi-Task Prediction & Quantification System.")
    add_p("Fig. 5: Multi-Stage Reliability, Calibration & Out-of-Distribution (OOD) Pipeline.")
    add_p("Fig. 6: Agronomic Decision Support & Extension Integration Interface.", space_after=12)

    # DETAILED DESCRIPTION OF THE DRAWINGS
    add_p("DETAILED DESCRIPTION OF THE DRAWINGS", bold=True, size=11, space_after=4)
    add_p("[0012] Figure 1 illustrates the overall system architecture and end-to-end dataflow of the Field-Level Crop Disease Intelligence Platform (101). The system comprises eight interconnected core modules:")
    add_p("The Foundation Vision Encoder Module (102) ingests unstructured canopy imagery and extracts rich 768-dimensional token embeddings via a frozen DINOv2 ViT-B/14 foundation model.")
    add_p("The Adaptive Grid Dense Patch Module (103) partitions field scenes into coordinate-indexed patches, capturing fine-grained lesion symptoms across field canopy plots.")
    add_p("The Spatial Graph Transformer Module (104) models inter-patch spatial propagation over an 8-connectivity topological graph using multi-head spatial self-attention.")
    add_p("The Temporal Transformer Progression Module (105) tracks multi-observation sequence history using a learnable CLS token to capture disease incubation velocity.")
    add_p("The Cross-Attention Multi-Modal Fusion Engine (106) fuses visual queries with spatial and temporal key-values, producing a unified 256-dimensional latent diagnostic vector.")
    add_p("The Dual-Head Prediction Engine (107) simultaneously generates 10-class disease logits and continuous severity regression percentages.")
    add_p("The Calibrated Reliability & OOD Pipeline (108) applies hybrid energy + Mahalanobis OOD detection, isotonic probability calibration, and EMA temporal stabilization.")
    add_p("The Agronomic Decision & Multilingual Interface (109) computes exact 16L knapsack sprayer chemical dosages, enforces FRAC anti-resistance rotation, and provides multilingual voice guidance.")
    
    add_p("[0013] Figure 2 details the Foundation Vision & Dense Patch Processing Subsystem (201). The Field Image Input Unit (202) captures field canopy imagery. The Adaptive Grid Patch Partitioning Unit (203) divides the image into structured patches. The Frozen DINOv2 ViT-B/14 Backbone (204) processes the patches without weight modification. The CLS & Patch Token Extractor (205) extracts global CLS and dense patch token streams. The Spatial Coordinate Position Embedder (206) injects 2D grid coordinates, and the Dense Spatial Feature Matrix Unit (207) constructs a positioned spatial feature tensor.")

    add_p("[0014] Figure 3 illustrates the Spatial-Temporal Cross-Attention Fusion Engine (301). The Multi-Head Spatial Graph Transformer (302) models spatial lesion spread over an 8-connected grid. The Temporal Progression Transformer (303) models multi-day disease growth trajectories using a learnable CLS token. The Environmental Context Conditioning Unit (304) incorporates weather and microclimate vectors. The Cross-Attention Unit (305) dynamically weights visual queries against spatial and temporal key-values. The Unified Latent Diagnostic Representation Unit (306) projects the fused features into a 256-D latent diagnostic embedding.")

    add_p("[0015] Figure 4 illustrates the Dual-Head Multi-Task Prediction & Quantification System (401). The Latent Embedding Intake Unit (402) normalizes the 256-D fused vector. The 10-Class Disease Classification Head (403) outputs categorical class logits. The Continuous Severity Estimation Head (404) applies a bounded sigmoid activation to output canopy infection severity percentage. The Multi-Task Joint Loss Optimization Unit (405) balances cross-entropy and smooth L1 losses, while the Diagnostic Output Formatter (406) dispatches joint predictions.")

    add_p("[0016] Figure 5 outlines the Multi-Stage Reliability, Calibration & OOD Pipeline (501). The Image Quality Assessment Unit (502) filters blurred or corrupted captures. The Hybrid OOD Detection Unit (503) evaluates logit energy scores and Mahalanobis distances to reject non-crop inputs. The Calibration Unit (504) applies temperature scaling and isotonic regression to reduce ECE to ~1.18%. The EMA Temporal Stabilizer (505) smooths sequential predictions. The Reliability Safety Gate (506) suppresses uncertain classifications, and the Calibrated Dispatcher (507) routes verified diagnostics to downstream engines.")

    add_p("[0017] Figure 6 illustrates the Agronomic Decision Support & Extension Integration Interface (601). The Diagnostic Ingestion Unit (602) receives calibrated disease class and severity. The ICAR/CIBRC Protocol Engine (603) verifies registered active ingredients and package of practices. The Knapsack Sprayer Dosage Calculator (604) computes exact chemical dilution per 16L tank and per acre. The FRAC Anti-Resistance Manager (605) tracks chemical modes of action to enforce rotation. The Multilingual Voice Synthesis Engine (606) generates audio guidance in Kannada, Hindi, Telugu, and English. The Digital Extension Portals Connector (607) interfaces with Karnataka Raita Mitra, Samrakshane, Bhoomi, and district KVK networks.", space_after=12)

    # CLAIMS
    add_p("CLAIMS", bold=True, size=11, space_after=4)
    add_p("We Claim:", bold=True, size=11, space_after=6)
    
    claims = [
        ("Claim 1:", "An end-to-end field-level crop disease intelligence platform comprising:\n"
                     "a foundation vision encoder module utilizing a pre-trained, frozen vision transformer (DINOv2 ViT-B/14) configured to extract high-dimensional latent visual tokens from field canopy imagery without requiring bounding box annotations;\n"
                     "an adaptive grid dense patch processing module configured to segment canopy scenes into coordinate-indexed spatial patches;\n"
                     "a spatial graph transformer module configured to model inter-patch disease propagation across an 8-connectivity topological adjacency graph;\n"
                     "a temporal progression transformer module configured to track multi-observation historical scans using a learnable CLS token to model disease trajectory;\n"
                     "a cross-attention multi-modal fusion engine configured to dynamically fuse visual queries with spatial and temporal key-value embeddings into a unified latent diagnostic vector;\n"
                     "a dual-head multi-task prediction engine configured to simultaneously compute disease classification logits and a continuous bounded canopy severity percentage; and\n"
                     "a post-inference reliability pipeline configured to perform out-of-distribution (OOD) gating and probability calibration."),
        ("Claim 2:", "The platform of claim 1, wherein the spatial graph transformer module computes multi-head graph self-attention across 8-connected spatial grid neighbors to model lesion clustering and physical plot boundary constraints."),
        ("Claim 3:", "The platform of claim 1, wherein the temporal progression transformer module models sequential symptom evolution over time using a learnable CLS token that encapsulates disease incubation velocity."),
        ("Claim 4:", "The platform of claim 1, wherein the cross-attention fusion engine maps visual patch tokens as queries (Q) against spatial graph tokens and temporal sequence tokens as keys (K) and values (V) to generate a 256-dimensional fused latent representation."),
        ("Claim 5:", "The platform of claim 1, wherein the dual-head prediction engine employs a multi-task loss function balancing categorical cross-entropy classification loss and smooth L1 continuous severity regression loss via homoscedastic uncertainty weighting."),
        ("Claim 6:", "The platform of claim 1, wherein the post-inference reliability pipeline comprises a hybrid out-of-distribution (OOD) detector combining logit-space free energy scoring E(x; T) and latent Mahalanobis distance scoring D_M(x) to identify and reject non-crop and non-target imagery."),
        ("Claim 7:", "The platform of claim 1, wherein the post-inference reliability pipeline further comprises a probability calibration unit combining parametric logit temperature scaling and non-parametric isotonic regression to minimize Expected Calibration Error (ECE) to approximately 1.18%."),
        ("Claim 8:", "The platform of claim 1, further comprising an exponential moving average (EMA) temporal stabilizer configured to smooth prediction trajectories across consecutive video or camera frames."),
        ("Claim 9:", "The platform of claim 1, further comprising an ICAR/CIBRC-compliant agronomic decision engine configured to calculate exact chemical dilution volumes for 16-liter knapsack sprayers and enforce Fungicide Resistance Action Committee (FRAC) mode-of-action chemical rotation schedules."),
        ("Claim 10:", "A method for field-level crop disease intelligence and calibrated decision support using the platform of claim 1, the method comprising:\n"
                      "ingesting unstructured field canopy imagery and extracting dense foundation patch tokens;\n"
                      "computing spatial graph attention across patch topological neighbors and temporal attention across historical observations;\n"
                      "fusing multi-modal representations via cross-attention to simultaneously predict crop disease class and continuous severity percentage;\n"
                      "evaluating image quality, out-of-distribution energy scores, and calibrated probabilities to enforce a safety gate against uncertain predictions; and\n"
                      "generating knapsack sprayer dosage mathematics and multilingual voice guidance in regional languages including Kannada, Hindi, Telugu, and English.")
    ]
    
    for c_title, c_text in claims:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run_t = p.add_run(c_title + " ")
        run_t.bold = True
        run_t.font.name = 'Times New Roman'
        run_t.font.size = Pt(11)
        run_b = p.add_run(c_text)
        run_b.font.name = 'Times New Roman'
        run_b.font.size = Pt(11)

    # DATE AND SIGNATURE
    add_p("DATE AND SIGNATURE", bold=True, size=11, space_after=6)
    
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
        ("16-08-2026", "Brunda R Gowda", ""),
        ("16-08-2026", "Krupanka R Paled", ""),
        ("16-08-2026", "Rithesh Balaji C M", ""),
        ("16-08-2026", "Lohith S", ""),
        ("16-08-2026", "Mr. Sandeep Telkar R", ""),
        ("16-08-2026", "Dr. Likewin Thomas", ""),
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
    add_p("The present invention provides a comprehensive Field-Level Crop Disease Intelligence Platform (AgriPulse 2.0) that addresses the limitations of conventional single-leaf laboratory classifiers through foundation vision representations, spatial-temporal graph reasoning, and rigorous post-inference reliability calibration. The system utilizes a frozen DINOv2 foundation vision transformer (ViT-B/14) coupled with adaptive grid-based dense patch analysis to extract robust spatial features from unstructured field canopy imagery without requiring bounding box annotations. A Cross-Attention Spatio-Temporal Fusion network processes dense features through an 8-connectivity multi-head Graph Transformer for inter-patch structural disease modeling and a learnable-CLS-token Temporal Transformer for sequence progression tracking. A cross-attention mechanism dynamically fuses visual queries with spatial, temporal, and environmental key-value pairs into a unified 256-dimensional latent representation. A dual-head prediction engine simultaneously outputs 10-class categorical disease classifications and continuous canopy infection severity percentages. The architecture integrates a multi-stage reliability pipeline comprising logit energy and Mahalanobis distance out-of-distribution (OOD) gating, temperature scaling, isotonic regression calibration (achieving Expected Calibration Error ECE = 1.18%), and exponential moving average (EMA) temporal stabilization. The platform further incorporates an ICAR/CIBRC-compliant agronomic decision engine providing exact 16L knapsack sprayer dosage mathematics, FRAC anti-resistance chemical rotations, and multilingual voice guidance (Kannada, Hindi, Telugu, English) integrated with digital agricultural extension systems.", space_after=6)
    add_p("Keywords: Foundation Vision Models, DINOv2, Precision Agriculture, Graph Transformer, Temporal Transformer, Cross-Attention Fusion, Out-of-Distribution Detection, Probability Calibration, Dense Patch Analysis, Agronomic Decision Support.", italic=True, size=10)

    doc.save(os.path.join(OUTPUT_DIR, "Form 2_CompleteSpecifications.docx"))
    print("Saved Form 2_CompleteSpecifications.docx.")

create_form2_docx()

# ---------------------------------------------------------------------------
# 5. GENERATE DOMAIN PROGRAMS REFERENCE DOCX
# ---------------------------------------------------------------------------

def create_domain_programs_docx():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)
        
    def add_p(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT, size=11, space_after=6):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        return p

    add_p("Digital Agriculture and Crop Health Management Programs in Karnataka and India", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=14, space_after=12)
    add_p("A Comprehensive Technical Reference for Field-Level Crop Disease Intelligence and Extension Integration", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, size=11, space_after=16)

    programs = [
        {
            "num": "1",
            "name": "Karnataka Raita Mitra Portal & Raitha Samparka Kendras (RSK)",
            "link": "https://raitamitra.karnataka.gov.in/",
            "purpose": "To serve as the unified digital farmer interface and extension delivery platform for the Department of Agriculture, Government of Karnataka. It disseminates technical crop advisories, subsidy schemes, seed/fertilizer availability, and integrated pest/disease management guidelines to farmers across all taluks and gram panchayats.",
            "frequency": "Continuous real-time advisory and seasonal scheme updates.",
            "target": "Agricultural Officers (AOs), Assistant Agricultural Officers (AAOs), RSK extension personnel, and registered farmers.",
            "efficiency": "Provides extensive reach across Karnataka's farming community; however, field-level disease diagnostic capabilities traditionally depend on manual physical inspection by extension staff, creating diagnostic backlogs during sudden epidemic outbreaks.",
            "scheme": "Department of Agriculture, Government of Karnataka.",
            "flow": "Farmers report crop anomalies or request inputs at local RSKs or via web portal. AgriPulse 2.0 integrates directly via REST APIs to provide instant, calibrated disease diagnostics, continuous severity quantification, and ICAR-compliant knapsack dosage calculations."
        },
        {
            "num": "2",
            "name": "Samrakshane Portal (Karnataka Crop Insurance & Damage Assessment System)",
            "link": "https://samrakshane.karnataka.gov.in/",
            "purpose": "To administer the Pradhan Mantri Fasal Bima Yojana (PMFBY) and Weather-Based Crop Insurance Scheme (WBCIS) in Karnataka, enabling seamless crop insurance enrollment, loss assessment, yield estimation, and direct claim settlement into farmers' Aadhaar-linked bank accounts.",
            "frequency": "Seasonal enrollment and post-event crop damage assessment cycles.",
            "target": "Revenue inspectors, agricultural officers, insurance surveyors, and insured cultivators.",
            "efficiency": "Significantly automates insurance workflows, but manual crop damage assessment is prone to subjectivity, delayed claim settlements, and spatial sampling bias.",
            "scheme": "Pradhan Mantri Fasal Bima Yojana (PMFBY) / Government of Karnataka.",
            "flow": "Surveyors conduct field loss surveys. AgriPulse 2.0 provides objective, reproducible continuous disease severity percentages and GPS-tagged canopy damage heatmaps directly into Samrakshane API endpoints to accelerate fair claim disbursements."
        },
        {
            "num": "3",
            "name": "Bhoomi & Karnataka-GIS (K-GIS) Agricultural Plot Integration",
            "link": "https://landrecords.karnataka.gov.in/ / https://kgis.ksrsac.in/",
            "purpose": "To maintain digitized land ownership records (RTC / Pahani), spatial cadastral parcel boundaries, soil health records, and geospatial crop survey mapping across Karnataka.",
            "frequency": "Continuous land record maintenance and seasonal GIS cadastral updates.",
            "target": "Village Accountants, Tahsildars, KSRSAC spatial analysts, and landholders.",
            "efficiency": "Benchmark digital land registry in India, offering high geospatial resolution of agricultural plots.",
            "scheme": "Revenue Department & Karnataka State Remote Sensing Applications Centre (KSRSAC).",
            "flow": "AgriPulse 2.0 utilizes Bhoomi survey plot IDs and K-GIS parcel boundaries to anchor spatial graph transformer topologies, enabling plot-level disease propagation tracking and boundary-constrained spatial modeling."
        },
        {
            "num": "4",
            "name": "Karnataka Crop Survey Mobile Application (Bele Samikshe)",
            "link": "https://cropsurvey.karnataka.gov.in/",
            "purpose": "A mobile application system where farmers and field enumerators capture geo-tagged, timestamped photographs of standing crops in every survey parcel to establish official crop acreage and crop health records.",
            "frequency": "Mandatory survey conducted during Kharif, Rabi, and Summer seasons.",
            "target": "Farmers (self-survey mode) and Private Resident Enumerators (PRs).",
            "efficiency": "Captures millions of field crop photographs across Karnataka annually, creating a massive repository of field imagery.",
            "scheme": "Department of Agriculture and e-Governance, Karnataka.",
            "flow": "Field photos uploaded during Bele Samikshe are analyzed by AgriPulse 2.0's DINOv2 foundation vision backbone and OOD safety gate to automatically detect early disease hotspots, quantify severity, and notify district authorities."
        },
        {
            "num": "5",
            "name": "ICAR - Krishi Vigyan Kendra (KVK) Advisory Network",
            "link": "https://icar.org.in/ / https://kvk.icar.gov.in/",
            "purpose": "Agricultural science centers established by the Indian Council of Agricultural Research (ICAR) in every rural district to conduct frontline demonstrations, technology assessments, and agricultural training.",
            "frequency": "Continuous technology transfer, diagnostic field visits, and weekly agro-advisories.",
            "target": "KVK Subject Matter Specialists (SMS in Plant Pathology/Agronomy) and rural farmers.",
            "efficiency": "Provides highly authoritative agronomic expertise, but physical outreach is constrained by expert-to-farmer ratios (often 1 specialist per 50,000+ farmers).",
            "scheme": "Indian Council of Agricultural Research (ICAR), Ministry of Agriculture & Farmers Welfare.",
            "flow": "AgriPulse 2.0 incorporates ICAR's package of practices and CIBRC chemical regulations directly into its decision engine, standardizing agronomic advice and alerting KVK specialists to severe emerging epidemic clusters."
        },
        {
            "num": "6",
            "name": "Central Insecticides Board & Registration Committee (CIBRC) & FRAC Anti-Resistance Guidelines",
            "link": "https://cibrc.nic.in/ / https://www.frac.info/",
            "purpose": "To regulate the import, manufacture, sale, and safe agricultural use of pesticides in India, ensuring chemical safety, minimum residue limits (MRL), pre-harvest intervals (PHI), and preventing pathogen fungicide resistance buildup.",
            "frequency": "Statutory regulatory schedules and continuous pesticide label updates.",
            "target": "Pesticide manufacturers, agrochemical dealers, agricultural officers, and spray operators.",
            "efficiency": "Essential for consumer health and ecological safety, but rural farmers often lack access to dosage calculations and unwittingly repeat same-mode chemicals, causing rapid fungicide resistance.",
            "scheme": "Insecticides Act, 1968 / Directorate of Plant Protection, Quarantine & Storage (DPPQS).",
            "flow": "AgriPulse 2.0's decision engine automatically computes exact active ingredient dilution for standard 16L knapsack sprayers and enforces strict FRAC code rotation, preventing dangerous chemical overuse and pathogen resistance."
        }
    ]

    for prog in programs:
        add_p(f"{prog['num']}. Name of the Program: {prog['name']}", bold=True, size=11, space_after=2)
        add_p(f"Link: {prog['link']}", italic=True, size=9.5, space_after=2)
        add_p(f"Purpose / Aim / Objective: {prog['purpose']}", size=10.5, space_after=2)
        add_p(f"Frequency of Entry / Update: {prog['frequency']}", size=10.5, space_after=2)
        add_p(f"Target Stakeholders: {prog['target']}", size=10.5, space_after=2)
        add_p(f"Efficiency & Existing Challenges: {prog['efficiency']}", size=10.5, space_after=2)
        add_p(f"Governing Scheme / Department: {prog['scheme']}", size=10.5, space_after=2)
        add_p(f"Process Flow & AgriPulse 2.0 Integration: {prog['flow']}", size=10.5, space_after=10)

    doc.save(os.path.join(OUTPUT_DIR, "Digital Agriculture and Crop Health Management Programs in Karnataka and India.docx"))
    print("Saved Domain Programs DOCX.")

create_domain_programs_docx()

# ---------------------------------------------------------------------------
# 6. CREATE ZIP ARCHIVES
# ---------------------------------------------------------------------------

def make_zip(zip_name):
    zip_path = os.path.join(".", zip_name)
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(OUTPUT_DIR):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.join("AgriPulse System", os.path.relpath(file_path, OUTPUT_DIR))
                z.write(file_path, arcname)
    print(f"Created {zip_name} (Size: {os.path.getsize(zip_path)} bytes).")

make_zip("AgriPulse System.zip")
make_zip("AgriPulse_Patent_Package.zip")
print("All files generated and packaged successfully!")
