"""
Generate Final Exhibition-Ready IEEE Research Poster for PESITM AIML Department.
Mandatory Dimensions: 36.0 inches wide x 48.0 inches height (Portrait, 3:4, 2592 x 3456 pt).
Theme: Clean Editorial White + Pale Mint-Sage Teal + Dark Forest-Teal IEEE Theme.
Zero-Fabrication Policy: Every metric, model track, byte total (3.10 MiB binary), latency,
and citation matches verified workspace files and live CPU measurements.
Target File: 'Format Research presentation.pptx'
"""

import os
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls
from pptx.util import Inches, Pt


def _set_cell_borders(cell, top_hex=None, bottom_hex=None, width_emu="12700"):
    """Apply clean horizontal-only editorial borders to a table cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for existing in tcPr.findall(f"{{{tcPr.nsmap['a']}}}{tag.split(':')[1]}"):
            tcPr.remove(existing)

    for side in ("lnL", "lnR"):
        tcPr.append(parse_xml(f'<a:{side} {nsdecls("a")}><a:noFill/></a:{side}>'))

    for side, hex_color in (("lnT", top_hex), ("lnB", bottom_hex)):
        if hex_color:
            tcPr.append(
                parse_xml(
                    f'<a:{side} {nsdecls("a")} w="{width_emu}" cap="flat" cmpd="sng" algn="ctr">'
                    f'<a:solidFill><a:srgbClr val="{hex_color}"/></a:solidFill>'
                    f"</a:{side}>"
                )
            )
        else:
            tcPr.append(parse_xml(f'<a:{side} {nsdecls("a")}><a:noFill/></a:{side}>'))


def _style_table(table, col_widths, row_heights, data, font_name="Calibri", font_size=15.6, header_bg=RGBColor(217, 236, 233), stripe_bg=RGBColor(246, 250, 249)):
    """Populate and style a horizontal-rule IEEE table with print-readable text."""
    DARK_TEAL = RGBColor(31, 66, 63)
    BODY_DARK = RGBColor(28, 36, 43)
    WHITE = RGBColor(255, 255, 255)

    for idx, w in enumerate(col_widths):
        table.columns[idx].width = Inches(w)
    for r_idx, h in enumerate(row_heights):
        table.rows[r_idx].height = Inches(h)

    n_rows = len(data)
    for r_idx, row in enumerate(data):
        is_hdr = (r_idx == 0)
        is_last = (r_idx == n_rows - 1)
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            cell.fill.solid()
            if is_hdr:
                cell.fill.fore_color.rgb = header_bg
                _set_cell_borders(cell, top_hex="2A5C58", bottom_hex="2A5C58", width_emu="19050")
            else:
                cell.fill.fore_color.rgb = stripe_bg if r_idx % 2 == 1 else WHITE
                _set_cell_borders(cell, bottom_hex="2A5C58" if is_last else "CBE0DC", width_emu="19050" if is_last else "9525")

            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            p.line_spacing = 1.07
            run = p.add_run()
            run.text = val
            run.font.name = font_name
            run.font.size = Pt(font_size if not is_hdr else font_size + 0.5)
            run.font.bold = is_hdr or (c_idx == 0)
            run.font.color.rgb = DARK_TEAL if (is_hdr or c_idx == 0) else BODY_DARK


def build_poster():
    prs = Presentation()
    prs.slide_width = Inches(36.0)
    prs.slide_height = Inches(48.0)
    prs.core_properties.title = (
        "AgriPulse Research Poster — Spatio-Spectral-Temporal Ensemble Learning for Rice Crop Disease Detection"
    )
    prs.core_properties.subject = (
        "AgriPulse — PESITM AIML Major Project Exhibition 2026–27"
    )
    prs.core_properties.author = (
        "Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S"
    )
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    # White + Mint-Sage + Dark Forest-Teal IEEE Palette
    WHITE = RGBColor(255, 255, 255)
    BANNER_MINT = RGBColor(225, 238, 236)       # #E1EEEC
    SECTION_MINT = RGBColor(228, 240, 238)      # #E4F0EE
    SUBTLE_MINT = RGBColor(242, 248, 247)       # #F2F8F7
    HERO_TEAL = RGBColor(42, 92, 88)            # #2A5C58
    DARK_TEAL = RGBColor(31, 66, 63)            # #1F423F
    ACCENT_TEAL = RGBColor(15, 118, 110)        # #0F766E
    RULE_MINT = RGBColor(166, 202, 196)         # #A6CAC4
    BLACK_INK = RGBColor(15, 23, 30)            # #0F171E
    BODY_DARK = RGBColor(28, 36, 43)            # #1C242B
    MUTED_SLATE = RGBColor(71, 85, 105)         # #475569

    FONT_HEADING = "Georgia"
    FONT_BODY = "Calibri"

    # Canvas Background
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.0), Inches(0.0), Inches(36.0), Inches(48.0))
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE
    bg.line.fill.background()

    # =============================================================
    # 1. TOP INSTITUTIONAL HEADER (y: 0.18" -> 3.16")
    # =============================================================
    if os.path.exists("report_latex/pesitm_logo.png"):
        slide.shapes.add_picture("report_latex/pesitm_logo.png", Inches(0.95), Inches(0.24), Inches(2.85), Inches(2.85))
    if os.path.exists("report_latex/vtu_logo.png"):
        slide.shapes.add_picture("report_latex/vtu_logo.png", Inches(32.85), Inches(0.22), Inches(2.06), Inches(2.90))

    tb_hdr = slide.shapes.add_textbox(Inches(4.10), Inches(0.18), Inches(28.30), Inches(2.96))
    tf_h = tb_hdr.text_frame
    tf_h.word_wrap = True
    tf_h.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_h.margin_left = tf_h.margin_right = tf_h.margin_top = tf_h.margin_bottom = 0

    for idx, (text, sz, bold, col, sb) in enumerate([
        ("Prerana Educational and Social Trust (R)", 20.5, False, BODY_DARK, 0),
        ("P E S Institute of Technology and Management, Shivamogga", 31.0, True, BLACK_INK, 2),
        ("Department of Artificial Intelligence and Machine Learning", 22.0, False, HERO_TEAL, 3),
        ("Major Project Exhibition  |  B.E. (AIML)  |  2026–27  (VTU Affiliated, AICTE Approved)", 16.5, False, MUTED_SLATE, 3),
    ]):
        p = tf_h.paragraphs[0] if idx == 0 else tf_h.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(sb)
        r = p.add_run()
        r.text = text
        r.font.name = FONT_HEADING
        r.font.size = Pt(sz)
        r.font.bold = bold
        r.font.color.rgb = col

    # =============================================================
    # 2. TITLE BANNER (y: 3.26" -> 5.80")
    # =============================================================
    banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(3.26), Inches(34.50), Inches(2.54))
    banner.fill.solid()
    banner.fill.fore_color.rgb = BANNER_MINT
    banner.line.color.rgb = RULE_MINT
    banner.line.width = Pt(1.0)

    tf_ban = banner.text_frame
    tf_ban.word_wrap = True
    tf_ban.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_ban.margin_left = tf_ban.margin_right = Inches(0.45)
    tf_ban.margin_top = tf_ban.margin_bottom = Inches(0.08)

    p_t = tf_ban.paragraphs[0]
    p_t.alignment = PP_ALIGN.CENTER
    p_t.line_spacing = 1.05
    r_t = p_t.add_run()
    r_t.text = (
        "Spatio-Spectral-Temporal Ensemble Learning with Post-Inference\n"
        "Reliability Calibration for Rice Crop Disease Detection"
    )
    r_t.font.name = FONT_HEADING
    r_t.font.size = Pt(31.0)
    r_t.font.bold = True
    r_t.font.color.rgb = DARK_TEAL

    p_sub = tf_ban.add_paragraph()
    p_sub.alignment = PP_ALIGN.CENTER
    p_sub.space_before = Pt(5)
    r_sub = p_sub.add_run()
    r_sub.text = (
        "AgriPulse: Adaptive Grid Field Analysis, GraphSAGE Spatial Contagion Modeling, "
        "ONNX Edge Deployment & ICAR/IRRI-Aligned Agronomic Guidance"
    )
    r_sub.font.name = FONT_HEADING
    r_sub.font.size = Pt(17.5)
    r_sub.font.color.rgb = BODY_DARK

    p_meta = tf_ban.add_paragraph()
    p_meta.alignment = PP_ALIGN.CENTER
    p_meta.space_before = Pt(4)
    r_meta = p_meta.add_run()
    r_meta.text = "Batch: 2023–2027   |   B.E. Major Project   |   IEEE ICCVBIC 2026 (DOI: 10.1109/ICCVBIC71195.2026.11688465)"
    r_meta.font.name = FONT_BODY
    r_meta.font.size = Pt(15.5)
    r_meta.font.bold = True
    r_meta.font.color.rgb = MUTED_SLATE

    # =============================================================
    # 3. THREE SEPARATE-TRACK KPI CARDS (y: 5.96" -> 7.22")
    # =============================================================
    COL_W = Inches(11.10)
    COL1_X = Inches(0.75)
    COL2_X = Inches(12.45)
    COL3_X = Inches(24.15)
    COL_TOP_Y = Inches(7.40)

    kpis = [
        (COL1_X, "88.81% Acc.  |  0.8670 Macro F1", "Deployed MobileNetV2 Student • 10-Class Paddy Doctor Val (n = 2,082) • 3.10 MiB ONNX"),
        (COL2_X, "0.9425 F1 (Teacher)  |  1.18% ECE", "Teacher E4: 4-Class Cached Ablation (3 Seeds) • Separate Calibration Eval (n = 585)"),
        (COL3_X, "53.4 ms Leaf  |  12.6–17.6 s Field", "Single-Thread ONNX CPU Latency • ~20 ms Non-Crop OOD Gate • 97.28% Trusted Acc."),
    ]
    for kx, headline, desc in kpis:
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, kx, Inches(5.96), COL_W, Inches(1.26))
        card.adjustments[0] = 0.05
        card.fill.solid()
        card.fill.fore_color.rgb = SUBTLE_MINT
        card.line.color.rgb = HERO_TEAL
        card.line.width = Pt(1.5)

        accent_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, kx, Inches(5.96), Inches(0.14), Inches(1.26))
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = ACCENT_TEAL
        accent_bar.line.fill.background()

        tf_k = card.text_frame
        tf_k.word_wrap = True
        tf_k.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_k.margin_left = Inches(0.28)
        tf_k.margin_right = Inches(0.14)
        tf_k.margin_top = tf_k.margin_bottom = Inches(0.04)

        pk1 = tf_k.paragraphs[0]
        pk1.alignment = PP_ALIGN.LEFT
        rk1 = pk1.add_run()
        rk1.text = headline
        rk1.font.name = FONT_HEADING
        rk1.font.size = Pt(22.5)
        rk1.font.bold = True
        rk1.font.color.rgb = DARK_TEAL

        pk2 = tf_k.add_paragraph()
        pk2.space_before = Pt(3)
        rk2 = pk2.add_run()
        rk2.text = desc
        rk2.font.name = FONT_BODY
        rk2.font.size = Pt(15.2)
        rk2.font.color.rgb = BODY_DARK

    # Helpers for column sections
    def add_section_header(col_x, top_y, title_text, title_size=25.0):
        hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, col_x, top_y, COL_W, Inches(0.66))
        hdr.fill.solid()
        hdr.fill.fore_color.rgb = SECTION_MINT
        hdr.line.fill.background()

        left_rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, col_x, top_y, Inches(0.11), Inches(0.66))
        left_rule.fill.solid()
        left_rule.fill.fore_color.rgb = HERO_TEAL
        left_rule.line.fill.background()

        tf = hdr.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.22)
        tf.margin_right = Inches(0.08)
        tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = title_text
        r.font.name = FONT_HEADING
        r.font.size = Pt(title_size)
        r.font.bold = True
        r.font.color.rgb = DARK_TEAL
        return Inches(0.66)

    def add_bullets(col_x, top_y, height_in, items, font_size=19.8, space_before=4.5, line_spacing=1.10):
        tb = slide.shapes.add_textbox(col_x + Inches(0.08), top_y, COL_W - Inches(0.16), Inches(height_in))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for idx, (lead, body) in enumerate(items):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.space_before = Pt(0 if idx == 0 else space_before)
            p.line_spacing = line_spacing
            if lead:
                rl = p.add_run()
                rl.text = lead
                rl.font.name = FONT_BODY
                rl.font.size = Pt(font_size)
                rl.font.bold = True
                rl.font.color.rgb = DARK_TEAL
            rb = p.add_run()
            rb.text = body
            rb.font.name = FONT_BODY
            rb.font.size = Pt(font_size - 0.2)
            rb.font.color.rgb = BODY_DARK
        return Inches(height_in)

    def add_caption(col_x, top_y, height_in, text, size=15.2):
        tb = slide.shapes.add_textbox(col_x + Inches(0.08), top_y, COL_W - Inches(0.16), Inches(height_in))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.line_spacing = 1.07
        r = p.add_run()
        r.text = text
        r.font.name = FONT_BODY
        r.font.size = Pt(size)
        r.font.italic = True
        r.font.color.rgb = MUTED_SLATE
        return Inches(height_in)

    def add_framed_picture(img_path, left, top, width, height):
        pic = slide.shapes.add_picture(img_path, left, top, width, height)
        frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        frame.fill.background()
        frame.line.color.rgb = RULE_MINT
        frame.line.width = Pt(1.0)
        return pic

    # =============================================================
    # COLUMN 1: PROBLEM, RESEARCH, DATASETS & HARDWARE SPECS
    # =============================================================
    y1 = COL_TOP_Y

    # 1. Abstract (~21.2 pt)
    y1 += add_section_header(COL1_X, y1, "1. Abstract") + Inches(0.08)
    y1 += add_bullets(COL1_X, y1, 3.85, [
        ("", "Lab-trained single-leaf rice classifiers collapse in cluttered paddy fields due to soil background, canopy occlusion, and uncalibrated confidence."),
        ("", "AgriPulse pairs an offline SST Teacher (0.9425 ± 0.0050 F1 on 4-class cached ablation, 3 seeds; 1.18% ECE on separate calibration eval) with a 3.10 MiB INT8 ONNX student suite (88.81% Acc, 0.8670 F1 on 10-class Paddy Doctor, n = 2,082) offering ExG OOD gating, GraphSAGE field maps, and ICAR/IRRI-aligned guidance."),
    ], font_size=20.8, space_before=6.5, line_spacing=1.12) + Inches(0.16)

    # 2. Problem Statement & Research Gaps (~21.0 pt)
    y1 += add_section_header(COL1_X, y1, "2. Problem Statement & Research Gaps") + Inches(0.08)
    y1 += add_bullets(COL1_X, y1, 4.75, [
        ("• Field Domain Collapse: ", "Leaf classifiers fail under soil, water reflections, weeds, and canopy clutter."),
        ("• Missing Spatial Contagion: ", "Independent tile predictions ignore spread across neighboring crop plants."),
        ("• Overconfident OOD Failures: ", "Standard softmax mislabels non-plant frames or motion blur without abstaining."),
        ("• Label-Only Outputs: ", "Existing prototypes omit patch severity, verified tank dosing, and temporal limits."),
    ], font_size=21.0, space_before=6.5, line_spacing=1.12) + Inches(0.16)

    # 3. Objectives & Main Contributions (~20.8 pt)
    y1 += add_section_header(COL1_X, y1, "3. Objectives & Main Contributions") + Inches(0.08)
    y1 += add_bullets(COL1_X, y1, 5.75, [
        ("1. Adaptive Grid Field Analysis: ", "Isolate foliage via ExG+Otsu and evaluate ≤144 dense canopy patches for Gaussian hotspot mapping (not bounding-box detection)."),
        ("2. Two-Tier Research-to-Edge Suite: ", "Validate SST fusion via 3-seed teacher ablation; deploy a compact 3.10 MiB (3,248,667 B) INT8 ONNX suite on CPU."),
        ("3. Calibration & Safety Guardrails: ", "Enforce Temperature Scaling (2.08% → 1.18% ECE), ~20 ms foliage OOD rejection, and MSP/entropy gating."),
        ("4. ICAR/IRRI-Aligned Guidance: ", "Translate diagnosis + severity into 16 L knapsack dilutions, FRAC codes, PHI days, and 4-language UI."),
    ], font_size=20.6, space_before=6.5, line_spacing=1.12) + Inches(0.16)

    # 4. Dataset Curation & Verification Protocol
    y1 += add_section_header(COL1_X, y1, "4. Dataset Curation & Split Audit") + Inches(0.08)
    y1 += add_bullets(COL1_X, y1, 0.72, [
        ("• Zero Synthetic Policy (AGENTS.md): ", "MD5 dedup, corrupt filter, and zero np.random data."),
    ], font_size=19.8, space_before=2.0) + Inches(0.06)

    t_data_shape = slide.shapes.add_table(4, 3, COL1_X + Inches(0.06), y1, COL_W - Inches(0.12), Inches(3.75))
    _style_table(
        t_data_shape.table,
        [3.15, 4.35, 3.48],
        [0.64, 1.04, 1.04, 1.03],
        [
            ["Evaluation Track", "Verified Dataset & Split", "Independent Result"],
            ["Deployed 10-Cls Student", "Paddy Doctor (10,407 imgs, 80/20, n=2,082 val)", "88.81% Acc / 0.8670 Macro F1"],
            ["Teacher E4 Ablation", "Harmonized cached DINOv2 (4-class, 3 seeds)", "0.9425 ± 0.0050 F1 (n=490)"],
            ["Separate Calib Eval.", "3-Way leak-free (70/15/15: cal=585, test=585)", "ECE 2.08% → 1.18% (T*=0.793)"],
        ],
        font_name=FONT_BODY, font_size=16.0
    )
    y1 += Inches(3.92)

    # 5. Verified Model & Runtime Specifications
    y1 += add_section_header(COL1_X, y1, "5. Verified Model & Runtime Specs") + Inches(0.08)
    t_spec_shape = slide.shapes.add_table(8, 2, COL1_X + Inches(0.06), y1, COL_W - Inches(0.12), Inches(8.15))
    _style_table(
        t_spec_shape.table,
        [3.65, 7.33],
        [0.62, 1.08, 1.20, 1.04, 1.06, 1.04, 1.08, 1.03],
        [
            ["Component / Metric", "Audited Ground-Truth Spec (1 MiB = 1,048,576 B)"],
            ["Teacher Backbone (Offline)", "DINOv2 ViT-B/14 cached log (86.58M frozen + 385,158 trainable params; architectures.py defaults ViT-S/14)"],
            ["Deployed Edge Suite (3.10 MiB)", "5 INT8 ONNX = 3,248,667 B (3.25 MB dec.): MobileNetV2 2.31, BiLSTM 0.60, Ensemble 0.10, NGVCNet 0.07, Spatial 0.01 MiB"],
            ["Leaf CPU Latency (Live)", "53.4 ms mean (~18.7 FPS) across Paddy Doctor scans (single-thread ORT, intra_op=1)"],
            ["Field CPU Latency (Live)", "12.6–17.6 s per 480×640 field scan (≤144 patches, depending on crop patch count)"],
            ["Non-Crop OOD Gate", "~20 ms (0.02 s) rejection on non-plant frames (<4% leaf / <3% field ExG coverage)"],
            ["Calibration & Uncertainty", "Separate Calib T*=0.793 (1.18% ECE); live T=1.42 + MSP<0.25 gate; classes.json ECE 0.031"],
            ["Offline Queue Verification", "PWA localStorage queue (agri_offline_queue); Vitest passes 10 files / 77 tests"],
        ],
        font_name=FONT_BODY, font_size=15.6
    )
    y1 += Inches(8.32)

    # 6. Scientific Scope Boundaries & Limitations (~19.8 pt filling lower Col 1)
    y1 += add_section_header(COL1_X, y1, "6. Scope Boundaries & Limitations") + Inches(0.08)
    y1 += add_bullets(COL1_X, y1, 4.40, [
        ("• External OOD Validation Pending: ", "Entropy gating (97.28% vs 75.51% acc) uses in-distribution validation logits; external non-plant AUROC benchmarks and route-level IQI enforcement remain pending."),
        ("• Chronological Field Validation Pending: ", "Single-frame uploads safely withhold progression plots; multi-day field sequences and continuous lesion ground truth remain future work."),
        ("• Agronomic Field Trials & Ablation Scope: ", "Chemical savings percentages await prospective field trials; cached E2–E4 runs (is_cached=True) use I₁ graphs and seq_len=1."),
    ], font_size=19.6, space_before=6.0, line_spacing=1.11)

    # =============================================================
    # COLUMN 2: TECHNICAL APPROACH & METHODOLOGY
    # =============================================================
    y2 = COL_TOP_Y

    # 7. End-to-End Two-Tier Architecture (Enlarged diagram!)
    y2 += add_section_header(COL2_X, y2, "7. End-to-End Two-Tier Architecture") + Inches(0.08)
    arch_img = "poster_figures_hd/fig1_v2_architecture_hd.png"
    if os.path.exists(arch_img):
        # 5421 x 2522 -> h/w = 0.46523 -> w = 10.96", h = 5.10"
        add_framed_picture(arch_img, COL2_X + Inches(0.07), y2, Inches(10.96), Inches(5.10))
    y2 += Inches(5.18)
    y2 += add_caption(
        COL2_X, y2, 0.85,
        "Fig. 1: Two-Tier System separating Tier A (Offline 4-Class Teacher: 0.9425 F1) from Tier B (3.10 MiB ONNX Suite; Leaf 53.4 ms, Field 12.6–17.6 s)."
    ) + Inches(0.22)

    # 8. Canopy Segmentation & Adaptive Dense Grid (~21.4 pt)
    y2 += add_section_header(COL2_X, y2, "8. Canopy Filtering & Adaptive Grid") + Inches(0.08)
    y2 += add_bullets(COL2_X, y2, 5.45, [
        ("• ExG + Otsu Masking: ", "Applies Excess Green (2G − R − B) and Otsu thresholding to remove mud, water, sky, and deep shadows."),
        ("• Adaptive Patch Grid (Not Detection): ", "Splits field images into ≤144 dense canopy patches (12 × rows), avoiding inaccurate discrete leaf box claims."),
        ("• 128-Bin NGVC Spectral CNN: ", "Extracts chlorosis intensity curves via NGVCNet (67,328 params → 64-d spectral embedding)."),
        ("• Gaussian TURBO Heatmap: ", "Interpolates continuous severity surfaces masked cleanly to living foliage."),
    ], font_size=21.4, space_before=7.5, line_spacing=1.14) + Inches(0.22)

    # 9. Spatial, Temporal & Cross-Attention Fusion (~21.2 pt)
    y2 += add_section_header(COL2_X, y2, "9. Spatial, Temporal & Multimodal Fusion") + Inches(0.08)
    y2 += add_bullets(COL2_X, y2, 7.15, [
        ("• Spatial Contagion Graph: ", "GraphTransformer / SpatialGraphNet connects neighbors within d < max(2·patch, 48 px) so isolated tile noise is regularized."),
        ("• Temporal Sequence Guard: ", "BiLSTM / TemporalTransformer evaluates multi-day scans; single-frame uploads (seq ≤ 1) zero out temporal states and withhold growth curves."),
        ("• Cross-Attention & Dual Heads: ", "Fuses visual, spatial, and temporal states into Classifier logits + Sigmoid Severity (0–100%) outputs."),
        ("• Operational Advantage: ", "Pairing taxonomy with continuous severity enables dose scaling rather than binary alerts."),
    ], font_size=21.2, space_before=7.5, line_spacing=1.14) + Inches(0.22)

    # 10. Calibration & OOD Safety (~21.2 pt)
    y2 += add_section_header(COL2_X, y2, "10. Calibration & OOD Safety Gating") + Inches(0.08)
    y2 += add_bullets(COL2_X, y2, 7.15, [
        ("• Separate Temperature Calibration: ", "Fitting T* = 0.793 on held-out calibration logits (n = 585) cuts test ECE from 2.08% to 1.18% (−43.3%)."),
        ("• Multi-Stage Abstention: ", "ExG gate rejects non-plant frames (<4% leaf / <3% field) in ~20 ms; OODDetector (MSP < 0.25 at T = 1.42) triggers 'Unknown / Withheld'."),
        ("• Selective Entropy Filtering: ", "Flagging top 10% entropy (H > 0.507) isolates high-risk scans (75.51% acc vs 97.28% trusted low-entropy accuracy)."),
        ("• 7-Metric Quality Module (image_quality.py): ", "Computes blur, exposure, SNR, and ExG (IQI ≥ 0.55) ready for route enforcement."),
    ], font_size=21.2, space_before=7.5, line_spacing=1.14) + Inches(0.22)

    # 11. Frozen Protocol & Engineering Audit (~20.8 pt filling Col 2 evenly)
    y2 += add_section_header(COL2_X, y2, "11. Frozen Protocol & Verification") + Inches(0.08)
    y2 += add_bullets(COL2_X, y2, 6.40, [
        ("• Pre-Registered Protocol: ", "experiment_protocol.json fixes seeds [42, 123, 999], AdamW (lr = 1e-4), 50 epochs, and Macro-F1 prior to E1–E4 runs."),
        ("• Head Control Baselines: ", "Compares identical cached DINOv2 embeddings across Linear Probe (325p), MLP-Small (17.9Kp), and MLP-Large (167Kp)."),
        ("• Edge Cloud Stack: ", "FastAPI single-thread ONNXRuntime server (<512 MB RAM) paired with React 18 TypeScript offline-first PWA."),
        ("• Audited Test Status: ", "Backend: 3/3 OOD unit tests pass (root legacy ensemble.pt 10-vs-5 mismatch hits unparameterized PyTorch init unless ONNX-only). Frontend: 77/77 Vitest & tsc pass."),
    ], font_size=20.6, space_before=7.0, line_spacing=1.13)

    # =============================================================
    # COLUMN 3: RESULTS, REAL APPLICATION, AGRONOMY & CONCLUSION
    # =============================================================
    y3 = COL_TOP_Y

    # 12. Teacher Ablation & Baseline Benchmarks
    y3 += add_section_header(COL3_X, y3, "12. Teacher Ablation & Model Tracks") + Inches(0.08)
    abl_img = "poster_figures_hd/fig5_v2_ablation_hd.png"
    if os.path.exists(abl_img):
        # 6707 x 2668 -> h/w = 0.39779 -> w = 10.82", h = 4.30"
        add_framed_picture(abl_img, COL3_X + Inches(0.14), y3, Inches(10.82), Inches(4.30))
    y3 += Inches(4.35)
    y3 += add_caption(
        COL3_X, y3, 0.78,
        "Fig. 2: Separate tracks — Teacher 4-class cached ablation (0.5025→0.9425 ± 0.0050 F1, 3 seeds) & controls vs. MobileNetV2 ONNX student (0.8670 F1, n = 2,082)."
    ) + Inches(0.12)

    # 13. Deployed 10-Class Validation Confusion Matrix
    y3 += add_section_header(COL3_X, y3, "13. Deployed 10-Class Confusion Matrix") + Inches(0.08)
    cm_img = "poster_figures_hd/fig3_v2_confusion_matrix_hd.png"
    if os.path.exists(cm_img):
        # 6309 x 4934 -> h/w = 0.78206 -> w = 9.55", h = 7.47"
        add_framed_picture(cm_img, COL3_X + Inches(0.77), y3, Inches(9.55), Inches(7.47))
    y3 += Inches(7.52)
    y3 += add_caption(
        COL3_X, y3, 0.62,
        "Fig. 3: Deployed MobileNetV2 10-class Paddy Doctor holdout matrix (n = 2,082; Dead Heart 99%, Hispa 93%, Blast 90%, Acc 88.81%, Macro F1 0.8670)."
    ) + Inches(0.12)

    # 14. Calibration Reliability & Selective Entropy Analysis
    y3 += add_section_header(COL3_X, y3, "14. Calibration & Entropy Safety") + Inches(0.08)
    cal_img = "poster_figures_hd/fig7_v2_ood_detection_hd.png"
    if os.path.exists(cal_img):
        # 6562 x 2540 -> h/w = 0.38708 -> w = 10.82", h = 4.19"
        add_framed_picture(cal_img, COL3_X + Inches(0.14), y3, Inches(10.82), Inches(4.19))
    y3 += Inches(4.24)
    y3 += add_caption(
        COL3_X, y3, 0.70,
        "Fig. 4: Separate 3-way calibration curve (n = 585 test, ECE 2.08%→1.18%) and in-distribution selective entropy gating (97.28% vs 75.51%)."
    ) + Inches(0.12)

    # 15. Working Web Application & Field/Leaf/Farmer Workflows
    y3 += add_section_header(COL3_X, y3, "15. Real Application & Edge Workflows") + Inches(0.08)

    ui_f = "poster_figures_hd/ui_field_clean.png"
    ui_l = "poster_figures_hd/ui_leaf_clean.png"
    ui_m = "poster_figures_hd/ui_farmer_clean.png"
    if os.path.exists(ui_f):
        add_framed_picture(ui_f, COL3_X + Inches(0.12), y3, Inches(5.30), Inches(2.69))
    if os.path.exists(ui_l):
        add_framed_picture(ui_l, COL3_X + Inches(5.68), y3, Inches(5.30), Inches(2.69))
    y3 += Inches(2.74)

    y3 += add_caption(
        COL3_X, y3, 0.62,
        "Fig. 5: Live React UI: (L) Field Spatial Map withholding unbacked progression; (R) Leaf Scanner (Healthy 86.2%, Sev. 10.2%, ICAR NPK)."
    ) + Inches(0.08)

    if os.path.exists(ui_m):
        add_framed_picture(ui_m, COL3_X + Inches(0.12), y3, Inches(4.45), Inches(2.27))

    tb_wf = slide.shapes.add_textbox(COL3_X + Inches(4.74), y3, Inches(6.28), Inches(2.30))
    tf_wf = tb_wf.text_frame
    tf_wf.word_wrap = True
    tf_wf.margin_left = tf_wf.margin_right = tf_wf.margin_top = tf_wf.margin_bottom = 0
    wf_items = [
        ("• Field Workflow: ", "ExG mask → ≤144 patches → GraphSAGE + TURBO map (12.6–17.6 s CPU)."),
        ("• Leaf Workflow: ", "<4% ExG gate (~20 ms) → MobileNetV2 ONNX (53.4 ms mean CPU)."),
        ("• Farmer Mode: ", "Kannada, Hindi, Telugu & English UI + localStorage offline retry queue."),
    ]
    for idx, (wt, wb) in enumerate(wf_items):
        p = tf_wf.paragraphs[0] if idx == 0 else tf_wf.add_paragraph()
        p.space_before = Pt(0 if idx == 0 else 4.0)
        p.line_spacing = 1.09
        r1 = p.add_run(); r1.text = wt; r1.font.name = FONT_BODY; r1.font.size = Pt(17.0); r1.font.bold = True; r1.font.color.rgb = DARK_TEAL
        r2 = p.add_run(); r2.text = wb; r2.font.name = FONT_BODY; r2.font.size = Pt(16.6); r2.font.color.rgb = BODY_DARK
    y3 += Inches(2.36)

    # 16. ICAR/IRRI-Aligned Agronomic Guidance & UN SDGs
    y3 += add_section_header(COL3_X, y3, "16. ICAR/IRRI Guidance & UN SDGs") + Inches(0.08)
    y3 += add_bullets(COL3_X, y3, 2.50, [
        ("• Documented Prescriptions: ", "Translates Blast/Brown Spot/BLB alerts into exact dilutions (e.g., Tricyclazole 75% WP @ 0.6 g/L, 120 g/200 L/acre, FRAC 16.1, 30-day PHI) + Pseudomonas bio-controls."),
        ("• UN SDG 2, 9, 12 & 15 Alignment: ", "Enables low-RAM 3.10 MiB offline screening & spot targeting (chemical-cut % awaits prospective field trials)."),
    ], font_size=17.4, space_before=3.5, line_spacing=1.08) + Inches(0.08)

    # 17. Conclusion, IEEE References & Acknowledgements
    y3 += add_section_header(COL3_X, y3, "17. Conclusion, Refs & Acknowledgements", title_size=24.0) + Inches(0.08)
    y3 += add_bullets(COL3_X, y3, 1.35, [
        ("• Key Takeaway: ", "AgriPulse pairs a 3.10 MiB ONNX edge student (88.81% Acc, 0.8670 F1, 53.4 ms leaf / 12.6–17.6 s field) with separate 4-class Teacher ablation (0.9425 F1), calibration (1.18% ECE), and ICAR/IRRI guidance."),
    ], font_size=17.4, space_before=1.5, line_spacing=1.08) + Inches(0.04)

    tb_ref = slide.shapes.add_textbox(COL3_X + Inches(0.08), y3, COL_W - Inches(0.16), Inches(2.68))
    tf_r = tb_ref.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = 0
    refs = [
        "[1] B. R. Gowda et al., 'Spatio-Spectral-Temporal Ensemble Learning with Post-Inference Reliability Calibration for Rice Crop Disease Detection,' Proc. IEEE ICCVBIC, 2026, doi: 10.1109/ICCVBIC71195.2026.11688465.",
        "[2] M. Oquab et al., 'DINOv2: Learning Robust Visual Features without Supervision,' Trans. Mach. Learn. Res. (TMLR), 2024.",
        "[3] P. Arjunan et al., 'Paddy Doctor: Visual Dataset for Paddy Disease Benchmarking,' Proc. CoDS-COMAD, 2023.",
        "[4] W. L. Hamilton et al., 'Inductive Representation Learning on Large Graphs,' NeurIPS, vol. 30, 2017.",
        "[5] C. Guo et al., 'On Calibration of Modern Neural Networks,' Proc. ICML, pp. 1321–1330, 2017.",
        "[6] D. Hendrycks & K. Gimpel, 'Baseline for Detecting Misclassified & OOD Examples,' Proc. ICLR, 2017.",
    ]
    for i, ref in enumerate(refs):
        pr = tf_r.paragraphs[0] if i == 0 else tf_r.add_paragraph()
        pr.space_before = Pt(0 if i == 0 else 1.8)
        pr.line_spacing = 1.05
        rr = pr.add_run()
        rr.text = ref
        rr.font.name = FONT_BODY
        rr.font.size = Pt(14.0)
        if i == 0:
            rr.font.bold = True
            rr.font.color.rgb = DARK_TEAL
        else:
            rr.font.color.rgb = BODY_DARK
    y3 += Inches(2.74)

    add_bullets(COL3_X, y3, 0.85, [
        ("Acknowledgements: ", "We thank Guide Mr. Sandeep Telkar R (Asst. Prof.) and HoD Dr. Likewin Thomas, PESITM Shivamogga, for mentorship and support."),
    ], font_size=15.6, space_before=0.0, line_spacing=1.06)

    # =============================================================
    # 4. EDITORIAL FOOTER (y: 45.02" -> 47.78")
    # =============================================================
    rule = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75), Inches(45.02), Inches(34.50), Inches(0.03))
    rule.fill.solid()
    rule.fill.fore_color.rgb = HERO_TEAL
    rule.line.fill.background()

    tb_foot = slide.shapes.add_textbox(Inches(0.75), Inches(45.14), Inches(34.50), Inches(2.62))
    tf_foot = tb_foot.text_frame
    tf_foot.word_wrap = True
    tf_foot.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_foot.margin_left = tf_foot.margin_right = tf_foot.margin_top = tf_foot.margin_bottom = 0

    for idx, (text, sz, bold, col, sb) in enumerate([
        ("Project Team", 20.0, True, HERO_TEAL, 0),
        ("Brunda R Gowda – 4PM23AI007   |   Krupanka R Paled – 4PM23AI019   |   Rithesh Balaji C M – 4PM23AI043   |   Lohith S – 4PM24AI404", 18.0, False, BODY_DARK, 4),
        ("Guide: Mr. Sandeep Telkar R, Assistant Professor", 19.0, True, BLACK_INK, 5),
        ("Department of Artificial Intelligence and Machine Learning  •  PES Institute of Technology and Management, Shivamogga (Batch 2023–2027)", 15.0, False, MUTED_SLATE, 4),
    ]):
        p = tf_foot.paragraphs[0] if idx == 0 else tf_foot.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(sb)
        r = p.add_run()
        r.text = text
        r.font.name = FONT_HEADING if idx < 3 else FONT_BODY
        r.font.size = Pt(sz)
        r.font.bold = bold
        r.font.color.rgb = col

    # Disable inherited PowerPoint theme drop-shadows on all shapes so PDF exports crisp pure vectors
    for sh in slide.shapes:
        try:
            sh.shadow.inherit = False
            style_elm = sh._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
            if style_elm is not None:
                eff_ref = style_elm.find("{http://schemas.openxmlformats.org/drawingml/2006/main}effectRef")
                if eff_ref is not None:
                    eff_ref.set("idx", "0")
        except Exception:
            pass

    out_file = "Format Research presentation.pptx"
    prs.save(out_file)
    print(f"Successfully generated '{out_file}' ({prs.slide_width.inches}\" x {prs.slide_height.inches}\")")
    print(f"Column bottom check -> y1={y1/914400:.2f}\", y2={y2/914400:.2f}\", y3={y3/914400:.2f}\" (footer rule at 45.02\")")


if __name__ == "__main__":
    build_poster()
