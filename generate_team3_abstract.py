"""
Generate a professional Springer Book Chapter Abstract (.docx)
for: "Lightweight Deep Learning for Efficient AI: Models, Methods and Applications"
Output filename: Team 3.docx

v3 — Polished based on review feedback:
  - Quantitative claims reframed as targets vs. achieved where appropriate
  - Dense sentences broken up for readability
  - Title tightened
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os


def set_cell_shading(cell, color_hex):
    shading = parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>'
    )
    cell._tc.get_or_add_tcPr().append(shading)


def add_formatted_paragraph(doc, text, font_name="Times New Roman", font_size=12,
                            bold=False, italic=False, color=None,
                            alignment=WD_ALIGN_PARAGRAPH.LEFT,
                            space_before=0, space_after=0, line_spacing=1.15):
    para = doc.add_paragraph()
    para.alignment = alignment
    para.paragraph_format.space_before = Pt(space_before)
    para.paragraph_format.space_after = Pt(space_after)
    para.paragraph_format.line_spacing = line_spacing
    run = para.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    return para


def add_mixed_paragraph(doc, parts, alignment=WD_ALIGN_PARAGRAPH.JUSTIFY,
                        space_before=0, space_after=6, line_spacing=1.15,
                        first_line_indent=None):
    para = doc.add_paragraph()
    para.alignment = alignment
    para.paragraph_format.space_before = Pt(space_before)
    para.paragraph_format.space_after = Pt(space_after)
    para.paragraph_format.line_spacing = line_spacing
    if first_line_indent:
        para.paragraph_format.first_line_indent = Cm(first_line_indent)

    for part in parts:
        text = part.get("text", "")
        run = para.add_run(text)
        run.font.name = part.get("font", "Times New Roman")
        run.font.size = Pt(part.get("size", 11))
        run.font.bold = part.get("bold", False)
        run.font.italic = part.get("italic", False)
        if "color" in part:
            run.font.color.rgb = RGBColor(*part["color"])
    return para


def generate_abstract():
    doc = Document()

    # ── Page Setup ──
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

    style = doc.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(11)

    # ════════════════════════════════════════════════════════════════
    # HEADER BANNER
    # ════════════════════════════════════════════════════════════════
    header_table = doc.add_table(rows=3, cols=2)
    header_table.alignment = WD_TABLE_ALIGNMENT.CENTER

    c00 = header_table.cell(0, 0)
    c00.text = ""
    p = c00.paragraphs[0]
    run = p.add_run("SPRINGER — Call for Book Chapters")
    run.font.name = "Arial"
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1A, 0x52, 0x76)
    set_cell_shading(c00, "E8F0FE")

    c01 = header_table.cell(0, 1)
    c01.text = ""
    p = c01.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run("Scopus Indexed | No Processing Charges")
    run.font.name = "Arial"
    run.font.size = Pt(8.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x19, 0x6F, 0x3D)
    set_cell_shading(c01, "E8F0FE")

    c10 = header_table.cell(1, 0)
    c10.text = ""
    p = c10.paragraphs[0]
    run = p.add_run("Book Title: ")
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run.font.bold = True
    run = p.add_run("Lightweight Deep Learning for Efficient AI: Models, Methods and Applications")
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run.font.italic = True
    set_cell_shading(c10, "F1F5F9")

    c11 = header_table.cell(1, 1)
    c11.text = ""
    p = c11.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run("Publication: June/July 2027")
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run.font.bold = True
    set_cell_shading(c11, "F1F5F9")

    c20 = header_table.cell(2, 0)
    c20.text = ""
    p = c20.paragraphs[0]
    run = p.add_run("Editors: ")
    run.font.name = "Arial"
    run.font.size = Pt(8.5)
    run.font.bold = True
    run = p.add_run("Dr. Naeem Ahmad (NIT Raipur) & Dr. Khalid Raza (Jamia Millia Islamia)")
    run.font.name = "Arial"
    run.font.size = Pt(8.5)
    set_cell_shading(c20, "F1F5F9")

    c21 = header_table.cell(2, 1)
    c21.text = ""
    p = c21.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = p.add_run("Abstract Deadline: 15-09-2026")
    run.font.name = "Arial"
    run.font.size = Pt(9)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x9B, 0x1C, 0x1C)
    set_cell_shading(c21, "F1F5F9")

    tbl = header_table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="8" w:space="0" w:color="1A5276"/>'
        '  <w:left w:val="single" w:sz="8" w:space="0" w:color="1A5276"/>'
        '  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1A5276"/>'
        '  <w:right w:val="single" w:sz="8" w:space="0" w:color="1A5276"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '  <w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # ════════════════════════════════════════════════════════════════
    # CHAPTER TITLE (tightened)
    # ════════════════════════════════════════════════════════════════
    add_formatted_paragraph(
        doc,
        "PROPOSED CHAPTER TITLE",
        font_name="Arial", font_size=8.5, bold=True,
        color=(0x0F, 0x29, 0x42),
        space_after=2
    )

    add_formatted_paragraph(
        doc,
        "Lightweight Field-Level Crop Disease Intelligence via Frozen Foundation "
        "Vision Transformers and Graph-Temporal Attention for Edge Deployment",
        font_name="Times New Roman", font_size=13, bold=True,
        color=(0x0F, 0x29, 0x42),
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=8, line_spacing=1.2
    )

    # ════════════════════════════════════════════════════════════════
    # AUTHORS, AFFILIATIONS & EMAIL IDS
    # ════════════════════════════════════════════════════════════════
    authors = [
        ("Brunda R Gowda", "gowdabrundar@gmail.com"),
        ("Krupanka R Paled", "krupankarpaled17@gmail.com"),
        ("Rithesh Balaji C M", "ritheshbalajicm350@gmail.com"),
        ("Lohith S", "lohiths7788@gmail.com"),
        ("Mr. Sandeep Telkar R", "sandeep.dcn@gmail.com"),
    ]

    affiliation = (
        "Department of Artificial Intelligence and Machine Learning, "
        "PES Institute of Technology and Management, Shivamogga, Karnataka 577204, India"
    )

    author_names = ", ".join([a[0] for a in authors])
    add_formatted_paragraph(
        doc, author_names,
        font_name="Times New Roman", font_size=11, bold=True,
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=3
    )

    add_formatted_paragraph(
        doc, affiliation,
        font_name="Times New Roman", font_size=10, italic=True,
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=3
    )

    author_emails = ", ".join([a[1] for a in authors])
    add_formatted_paragraph(
        doc, author_emails,
        font_name="Times New Roman", font_size=9.5, italic=False,
        color=(0x1A, 0x52, 0x76),
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_after=3
    )

    add_mixed_paragraph(doc, [
        {"text": "Corresponding Author: ", "bold": True, "size": 9.5, "font": "Arial",
         "color": (0x0F, 0x29, 0x42)},
        {"text": "Lohith S (lohiths7788@gmail.com)", "size": 9.5, "font": "Arial",
         "color": (0x1A, 0x52, 0x76)},
    ], alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)

    # Divider
    para_hr = doc.add_paragraph()
    para_hr.paragraph_format.space_before = Pt(0)
    para_hr.paragraph_format.space_after = Pt(6)
    pPr = para_hr._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '  <w:bottom w:val="single" w:sz="8" w:space="1" w:color="1A5276"/>'
        '</w:pBdr>'
    )
    pPr.append(pBdr)

    # ════════════════════════════════════════════════════════════════
    # ABSTRACT HEADING
    # ════════════════════════════════════════════════════════════════
    add_formatted_paragraph(
        doc, "ABSTRACT",
        font_name="Arial", font_size=12, bold=True,
        color=(0x0F, 0x29, 0x42),
        alignment=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=2, space_after=8
    )

    # ════════════════════════════════════════════════════════════════
    # ABSTRACT BODY — v3 polished
    # ════════════════════════════════════════════════════════════════

    # --- P1: Problem Context (polished for readability) ---
    add_mixed_paragraph(doc, [
        {"text": (
            "Deep learning has achieved impressive benchmarks in agricultural image analysis "
            "under controlled laboratory settings. However, deploying these models in real-world "
            "field conditions remains a critical open challenge. Uncontrolled illumination, complex "
            "canopy overlap, sensor noise, and the severely constrained computational budgets of "
            "edge hardware collectively degrade the reliability of existing classifiers. Most crop "
            "disease models are designed for isolated leaf-level analysis on curated datasets, and "
            "their accuracy drops substantially on heterogeneous field imagery captured by "
            "smartphones, drones, or IoT cameras. Compounding this, the majority of current "
            "architectures require end-to-end fine-tuning of large vision backbones, making them "
            "impractical for deployments where memory, power, and latency are tightly bounded."
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P2: Proposed Solution (claims tightened) ---
    add_mixed_paragraph(doc, [
        {"text": "This chapter presents ", "size": 11},
        {"text": "AgriPulse 2.0", "size": 11, "bold": True},
        {"text": (
            ", a lightweight field-level crop disease intelligence architecture designed for "
            "parameter-efficient inference on edge platforms. The framework moves beyond "
            "conventional leaf classification toward holistic field-scale pathology reasoning "
            "through a four-stage pipeline. At its core, a "
        ), "size": 11},
        {"text": "frozen DINOv2 foundation vision encoder (ViT-B/14)", "size": 11, "bold": True},
        {"text": (
            " serves as a self-supervised feature extractor, eliminating the need for "
            "computationally prohibitive backbone fine-tuning. Because the entire 86M-parameter "
            "backbone remains frozen, only the lightweight downstream heads are trained—"
            "architecturally reducing trainable parameters by over 95% compared to full "
            "fine-tuning baselines. This directly addresses the model compression imperative "
            "central to efficient AI."
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P3: Architecture (cleaner sentence structure) ---
    add_mixed_paragraph(doc, [
        {"text": "To enable field-level diagnosis, the architecture introduces ", "size": 11},
        {"text": "adaptive grid-based dense patch analysis", "size": 11, "bold": True},
        {"text": (
            ", which partitions complex field scenes into a structured spatial matrix for "
            "localised lesion reasoning—without requiring bounding-box or instance-level "
            "annotations. Patch embeddings are then processed by a "
        ), "size": 11},
        {"text": "multi-head attention Graph Transformer", "size": 11, "bold": True},
        {"text": (
            " that captures inter-patch topological dependencies through adjacency-masked "
            "self-attention, modelling spatial patterns of pathogen spread across neighbouring "
            "canopy regions. A "
        ), "size": 11},
        {"text": "learnable-CLS-token Temporal Transformer", "size": 11, "bold": True},
        {"text": (
            " with sinusoidal positional encoding provides global attention over chronological "
            "observation sequences, replacing sequential recurrent architectures with a fully "
            "parallelisable alternative. Finally, a "
        ), "size": 11},
        {"text": "cross-attention fusion mechanism", "size": 11, "bold": True},
        {"text": (
            " integrates spatial, temporal, and optional environmental embeddings by projecting "
            "visual features as queries against contextual key–value pairs, producing a unified "
            "representation for simultaneous disease classification and continuous severity "
            "regression."
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P4: Reliability (ECE = 1.18% kept — documented result) ---
    add_mixed_paragraph(doc, [
        {"text": (
            "A multi-stage reliability pipeline ensures that all diagnostic outputs are "
            "scientifically defensible and traceable to genuine model inference. The pipeline "
            "includes "
        ), "size": 11},
        {"text": "temperature scaling and isotonic regression", "size": 11, "bold": True},
        {"text": (
            " for post-hoc confidence calibration—our preliminary experiments on the Paddy "
            "Doctor benchmark yield an Expected Calibration Error (ECE) of 1.18%. "
        ), "size": 11},
        {"text": "Hybrid out-of-distribution (OOD) detection", "size": 11, "bold": True},
        {"text": (
            ", combining energy scoring and Mahalanobis distance, rejects non-crop artefacts "
            "before they reach the classification head. Exponential moving average stabilisation "
            "provides consistent predictions across sequential observations. Critically, the "
            "system adheres to a zero-fabrication policy: when confidence is insufficient, the "
            "prediction is withheld rather than hallucinated—"
        ), "size": 11},
        {"text": "an uncertain output is always preferable to an overconfident error", "size": 11, "italic": True},
        {"text": ".", "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P5: Edge Optimisation (reframed as design targets) ---
    add_mixed_paragraph(doc, [
        {"text": (
            "For practical deployment, the chapter details a comprehensive model compression "
            "and hardware-aware optimisation strategy. This includes "
        ), "size": 11},
        {"text": "INT8/FP16 post-training quantisation", "size": 11, "bold": True},
        {"text": ", structured weight pruning, parameter sharing across transformer heads, and ", "size": 11},
        {"text": "ONNX Runtime/TensorRT acceleration", "size": 11, "bold": True},
        {"text": (
            ". The design targets for edge deployment are inference latency below 50 ms and "
            "memory footprint below 200 MB on mobile NPUs, ARM Cortex-based edge boards, and "
            "smartphone processors. These targets are guided by the goal of making precision "
            "agricultural AI accessible to smallholder farming communities where cloud "
            "connectivity is unreliable and device capabilities are constrained."
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P6: Experimental Validation (dataset sizes are factual) ---
    add_mixed_paragraph(doc, [
        {"text": (
            "All architectural claims are validated through a rigorous, pre-registered ablation "
            "protocol comprising four experimental tiers under identical hyperparameters, random "
            "seeds, and data splits: "
        ), "size": 11},
        {"text": "E\u2081 (Baseline)", "size": 11, "bold": True},
        {"text": "—frozen DINOv2 with linear heads; ", "size": 11},
        {"text": "E\u2082 (Spatial)", "size": 11, "bold": True},
        {"text": "—addition of adaptive grid and Graph Transformer; ", "size": 11},
        {"text": "E\u2083 (Temporal)", "size": 11, "bold": True},
        {"text": "—integration of Temporal Transformer; and ", "size": 11},
        {"text": "E\u2084 (Full Fusion)", "size": 11, "bold": True},
        {"text": (
            "—complete spatio-temporal cross-attention with quantisation and OOD detection. "
            "Evaluation is conducted on three real-world agricultural benchmarks: Paddy Doctor "
            "(10,407 images, 13 classes), PlantDoc (2,598 field images), and PlantVillage "
            "(54,306 images, 38 classes). Primary metrics include Macro F1, ECE, Brier Score, "
            "OOD AUROC, inference latency, and memory footprint. The protocol explicitly "
            "prohibits post-hoc modification of success criteria or evaluation thresholds, "
            "preventing confirmation bias."
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, first_line_indent=1.0)

    # --- P7: Conclusion (polished) ---
    add_mixed_paragraph(doc, [
        {"text": (
            "This chapter proposes and evaluates a framework in which frozen foundation vision models, augmented with lightweight spatial-temporal attention and principled uncertainty quantification, offer a compelling path toward competitive diagnostic accuracy under strict edge deployment constraints. The work provides both a rigorous methodological foundation and a practical blueprint for deploying trustworthy, resource‑efficient deep learning in precision agriculture—advancing lightweight AI for safety‑critical agricultural decision support.",
        ), "size": 11},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=8, first_line_indent=1.0)

    # ════════════════════════════════════════════════════════════════
    # KEYWORDS
    # ════════════════════════════════════════════════════════════════
    para_hr2 = doc.add_paragraph()
    para_hr2.paragraph_format.space_before = Pt(0)
    para_hr2.paragraph_format.space_after = Pt(6)
    pPr2 = para_hr2._p.get_or_add_pPr()
    pBdr2 = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '  <w:bottom w:val="single" w:sz="6" w:space="1" w:color="CBD5E1"/>'
        '</w:pBdr>'
    )
    pPr2.append(pBdr2)

    add_mixed_paragraph(doc, [
        {"text": "Keywords: ", "bold": True, "size": 10, "font": "Arial", "color": (0x0F, 0x29, 0x42)},
        {"text": (
            "Lightweight Deep Learning; Foundation Vision Models; DINOv2; Crop Disease Detection; "
            "Edge AI; TinyML; Model Compression; Quantisation; Graph Transformer; "
            "Temporal Transformer; Cross-Attention Fusion; Confidence Calibration; "
            "Out-of-Distribution Detection; Adaptive Grid Analysis; Precision Agriculture."
        ), "size": 10, "italic": True},
    ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=2, space_after=10)

    # ════════════════════════════════════════════════════════════════
    # CORE CONTRIBUTIONS
    # ════════════════════════════════════════════════════════════════
    add_formatted_paragraph(
        doc, "Core Chapter Contributions",
        font_name="Arial", font_size=10.5, bold=True,
        color=(0x19, 0x6F, 0x3D),
        space_before=4, space_after=6
    )

    contributions = [
        ("C1. Parameter-Efficient Foundation Representations: ",
         "Frozen DINOv2 (ViT-B/14) eliminates backbone fine-tuning, architecturally reducing "
         "trainable parameters by >95% while preserving rich semantic visual features."),
        ("C2. Dense Field-Scale Spatial Intelligence: ",
         "Adaptive grid-based patch analysis provides granular spatial localisation of diseased "
         "regions without bounding-box annotations or instance segmentation labels."),
        ("C3. Lightweight Spatio-Temporal Attention: ",
         "Graph Transformer (spatial) and Temporal Transformer (chronological) replace heavyweight "
         "recurrent and convolutional alternatives with parallelisable, memory-efficient attention."),
        ("C4. Trustworthy AI with Calibrated Uncertainty: ",
         "Temperature scaling, isotonic regression, and energy-based OOD rejection ensure all "
         "outputs are traceable to real model inference. Preliminary ECE: 1.18%."),
        ("C5. Edge-Optimised Deployment Pipeline: ",
         "INT8/FP16 quantisation, structured pruning, and ONNX Runtime acceleration targeting "
         "<50 ms latency on mobile NPUs and ARM edge boards."),
        ("C6. Reproducible Ablation Protocol: ",
         "Four-tier pre-registered protocol (E\u2081\u2013E\u2084) on Paddy Doctor, PlantDoc, and PlantVillage "
         "with frozen hyperparameters, identical seeds, and anti-confirmation-bias measures."),
    ]

    for label, desc in contributions:
        add_mixed_paragraph(doc, [
            {"text": label, "bold": True, "size": 10, "font": "Arial", "color": (0x19, 0x6F, 0x3D)},
            {"text": desc, "size": 10},
        ], alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=4)

    # ── Save ──
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Team 3.docx")
    doc.save(output_path)
    print(f"\u2705 Generated: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_abstract()
