import os
import pptx
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = pptx.Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors
    BG_DARK = RGBColor(11, 19, 30)       # #0B131E
    CARD_BG = RGBColor(18, 32, 49)       # #122031
    CARD_BORDER = RGBColor(26, 54, 74)   # #1A364A
    GREEN_ACCENT = RGBColor(0, 200, 150) # #00C896
    CYAN_ACCENT = RGBColor(0, 212, 255)  # #00D4FF
    GOLD_ACCENT = RGBColor(245, 200, 66) # #F5C842
    TEXT_MAIN = RGBColor(241, 245, 249)  # #F1F5F9
    TEXT_MUTED = RGBColor(148, 163, 184) # #94A3B8
    TEXT_DARK = RGBColor(15, 23, 42)

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background() # no line
        return bg

    def add_top_bar(slide, tag_text, title_text):
        # Header Tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.35))
        tf = tag_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = tag_text.upper()
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = GREEN_ACCENT
        p.font.name = "Segoe UI"

        # Main Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.72), Inches(11.7), Inches(0.6))
        tf2 = title_box.text_frame
        tf2.word_wrap = True
        tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
        p2 = tf2.paragraphs[0]
        p2.text = title_text
        p2.font.size = Pt(22)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MAIN
        p2.font.name = "Segoe UI"

        # Accent Line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.36), Inches(2.5), Inches(0.04))
        line.fill.solid()
        line.fill.fore_color.rgb = GREEN_ACCENT
        line.line.fill.background()

    def add_card(slide, left, top, width, height, title="", title_color=GREEN_ACCENT, bg_color=CARD_BG, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        card.adjustments[0] = 0.04 # small corner radius

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.16), width - Inches(0.4), Inches(0.4))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = title_color
            p.font.name = "Segoe UI"

        return card

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (WITH GUIDE NAME & TEAM MEMBERS)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # University & Department Header Banner
    banner = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.55), Inches(11.733), Inches(0.72))
    banner.fill.solid()
    banner.fill.fore_color.rgb = RGBColor(16, 42, 36)
    banner.line.color.rgb = GREEN_ACCENT
    banner.line.width = Pt(1)
    banner.adjustments[0] = 0.1
    btf = banner.text_frame
    btf.margin_top = Inches(0.12)
    bp1 = btf.paragraphs[0]
    bp1.text = "DEPARTMENT OF ARTIFICIAL INTELLIGENCE & MACHINE LEARNING  |  PESITM, SHIVAMOGGA"
    bp1.alignment = PP_ALIGN.CENTER
    bp1.font.size = Pt(11)
    bp1.font.bold = True
    bp1.font.color.rgb = GREEN_ACCENT
    bp1.font.name = "Segoe UI"
    bp2 = btf.add_paragraph()
    bp2.text = "Affiliated to Visvesvaraya Technological University (VTU), Belagavi  •  Academic Year 2026-2027"
    bp2.alignment = PP_ALIGN.CENTER
    bp2.font.size = Pt(9.5)
    bp2.font.color.rgb = TEXT_MUTED
    bp2.font.name = "Segoe UI"

    # Main Title Card
    title_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(11.733), Inches(2.4))
    title_card.fill.solid()
    title_card.fill.fore_color.rgb = CARD_BG
    title_card.line.color.rgb = GREEN_ACCENT
    title_card.line.width = Pt(1.5)
    title_card.adjustments[0] = 0.03
    ttframe = title_card.text_frame
    ttframe.word_wrap = True
    ttframe.margin_left = Inches(0.5)
    ttframe.margin_top = Inches(0.3)
    ttframe.margin_right = Inches(0.5)

    p_proj = ttframe.paragraphs[0]
    p_proj.text = "FINAL YEAR CAPSTONE PROJECT"
    p_proj.font.size = Pt(11)
    p_proj.font.bold = True
    p_proj.font.color.rgb = CYAN_ACCENT
    p_proj.font.name = "Segoe UI"

    p_title = ttframe.add_paragraph()
    p_title.text = "AgriPulse 2.0: Multi-Modal Field-Level Crop Disease Intelligence Platform"
    p_title.font.size = Pt(23)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_MAIN
    p_title.font.name = "Segoe UI"

    p_sub = ttframe.add_paragraph()
    p_sub.text = "With Spatio-Temporal Foundation Transformers, Calibrated Uncertainty, and Evidence-Backed Agronomic Guidance"
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = GREEN_ACCENT
    p_sub.font.name = "Segoe UI"

    # Left Card: Submitted by (Team Members)
    add_card(s1, Inches(0.8), Inches(4.1), Inches(5.7), Inches(2.8), title="Presented by (Team 3)", title_color=GREEN_ACCENT)
    t_box = s1.shapes.add_textbox(Inches(1.05), Inches(4.65), Inches(5.2), Inches(2.1))
    tf_team = t_box.text_frame
    tf_team.word_wrap = True
    tf_team.margin_left = tf_team.margin_top = tf_team.margin_right = tf_team.margin_bottom = 0
    members = [
        ("Brunda R Gowda", "USN: 4PM23AI007"),
        ("Krupanka R Paled", "USN: 4PM23AI019"),
        ("Rithesh Balaji C M", "USN: 4PM23AI043"),
        ("Lohith S", "USN: 4PM24AI404")
    ]
    for idx, (m_name, m_usn) in enumerate(members):
        p = tf_team.paragraphs[0] if idx == 0 else tf_team.add_paragraph()
        p.text = f"•  {m_name}"
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = TEXT_MAIN
        p.font.name = "Segoe UI"
        p_sub = tf_team.add_paragraph()
        p_sub.text = f"    {m_usn}"
        p_sub.font.size = Pt(10)
        p_sub.font.color.rgb = TEXT_MUTED
        p_sub.font.name = "Segoe UI"

    # Right Card: Project Guide
    add_card(s1, Inches(6.833), Inches(4.1), Inches(5.7), Inches(2.8), title="Under the Guidance of", title_color=CYAN_ACCENT)
    g_box = s1.shapes.add_textbox(Inches(7.1), Inches(4.7), Inches(5.2), Inches(2.0))
    tf_guide = g_box.text_frame
    tf_guide.word_wrap = True
    tf_guide.margin_left = tf_guide.margin_top = tf_guide.margin_right = tf_guide.margin_bottom = 0

    pg1 = tf_guide.paragraphs[0]
    pg1.text = "Mr. Sandeep Telkar R"
    pg1.font.size = Pt(18)
    pg1.font.bold = True
    pg1.font.color.rgb = CYAN_ACCENT
    pg1.font.name = "Segoe UI"

    pg2 = tf_guide.add_paragraph()
    pg2.text = "Assistant Professor\nDepartment of Artificial Intelligence & Machine Learning"
    pg2.font.size = Pt(12)
    pg2.font.color.rgb = TEXT_MAIN
    pg2.font.name = "Segoe UI"

    pg3 = tf_guide.add_paragraph()
    pg3.text = "\nPES Institute of Technology and Management (PESITM)\nShivamogga – 577 204, Karnataka"
    pg3.font.size = Pt(11)
    pg3.font.color.rgb = TEXT_MUTED
    pg3.font.name = "Segoe UI"

    # =========================================================================
    # SLIDE 2: INTRODUCTION (MOTIVATION & RESEARCH BACKGROUND)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_top_bar(s2, "1. Introduction — Motivation & Problem Context", "The Real-World Crisis in Crop Disease Intelligence")

    # 3 Column Cards
    col_w = Inches(3.7)
    gap = Inches(0.3)
    top_pos = Inches(1.6)
    card_h = Inches(5.3)

    # Card 1: Agricultural Impact
    add_card(s2, Inches(0.8), top_pos, col_w, card_h, title="Global & National Impact", title_color=GOLD_ACCENT)
    b1 = s2.shapes.add_textbox(Inches(1.0), top_pos + Inches(0.65), col_w - Inches(0.4), card_h - Inches(0.8))
    tf1 = b1.text_frame
    tf1.word_wrap = True
    tf1.margin_left = tf1.margin_top = tf1.margin_right = tf1.margin_bottom = 0
    pts1 = [
        ("• $220 Billion Annual Loss:", " Biotic plant pathogens destroy 20% to 40% of global agricultural harvest annually according to the FAO."),
        ("• Indian Staple Crop Vulnerability:", " Rice, maize, and vegetable crops suffer 15%–25% annual yield losses from fungal and bacterial pathogens (Rice Blast, Brown Spot, Leaf Scald)."),
        ("• Devastating Smallholder Impact:", " Resource-poor farmers lack timely agronomic expertise, causing delayed intervention or catastrophic total crop failure."),
        ("• Indiscriminate Chemical Use:", " Farmers over-spray uncalibrated chemical fungicides, driving pesticide resistance, ecological harm, and toxic soil runoff.")
    ]
    for idx, (h, b) in enumerate(pts1):
        p = tf1.paragraphs[0] if idx == 0 else tf1.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(10.5)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(10)

    # Card 2: The Lab-to-Field Covariate Shift
    add_card(s2, Inches(0.8) + col_w + gap, top_pos, col_w, card_h, title="The 'Lab-to-Field' Collapse", title_color=GREEN_ACCENT)
    b2 = s2.shapes.add_textbox(Inches(1.0) + col_w + gap, top_pos + Inches(0.65), col_w - Inches(0.4), card_h - Inches(0.8))
    tf2 = b2.text_frame
    tf2.word_wrap = True
    tf2.margin_left = tf2.margin_top = tf2.margin_right = tf2.margin_bottom = 0
    pts2 = [
        ("• Academic Lab Success vs Real World:", " Benchmark CNNs (ResNet, MobileNet, EfficientNet) report >99% test accuracy on clean laboratory datasets (e.g. PlantVillage)."),
        ("• Severe Accuracy Collapse (<50%):", " When evaluated on unstructured field canopies, standard models fail due to severe distribution and covariate shifts."),
        ("• Uncontrolled Environmental Noise:", " Severe sunlight glare, leaf occlusions, complex weed/soil backgrounds, shadows, and camera motion blur destroy traditional feature extractors."),
        ("• Single Leaf Isolation Myth:", " Farmers do not inspect sterile, isolated single leaves in labs; they manage multi-acre canopy fields with dense pathogen interactions.")
    ]
    for idx, (h, b) in enumerate(pts2):
        p = tf2.paragraphs[0] if idx == 0 else tf2.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(10.5)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(10)

    # Card 3: Critical AI Gaps
    add_card(s2, Inches(0.8) + (col_w + gap)*2, top_pos, col_w, card_h, title="Critical AI Failures in SOTA", title_color=CYAN_ACCENT)
    b3 = s2.shapes.add_textbox(Inches(1.0) + (col_w + gap)*2, top_pos + Inches(0.65), col_w - Inches(0.4), card_h - Inches(0.8))
    tf3 = b3.text_frame
    tf3.word_wrap = True
    tf3.margin_left = tf3.margin_top = tf3.margin_right = tf3.margin_bottom = 0
    pts3 = [
        ("• Spatial & Temporal Blindness:", " Existing architectures evaluate single static snapshots, ignoring spatial pathogen spread across neighbors and progression across time."),
        ("• Dangerous Overconfidence:", " Modern deep networks are poorly calibrated—frequently outputting 95%+ confidence on wrong diagnoses or random non-crop inputs."),
        ("• Zero OOD Filtering:", " Traditional leaf classifiers classify dogs, roads, and weeds as rice diseases instead of safely rejecting Out-of-Distribution anomalies."),
        ("• Absence of Dosage Prescription:", " Systems stop at diagnostic labels and fail to calculate actionable, ICAR-compliant chemical spray tank dosages.")
    ]
    for idx, (h, b) in enumerate(pts3):
        p = tf3.paragraphs[0] if idx == 0 else tf3.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(11)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(10.5)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(10)

    # =========================================================================
    # SLIDE 3: INTRODUCTION (SOLUTION OVERVIEW & PARADIGM SHIFT)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_top_bar(s3, "1. Introduction — Proposed Solution", "AgriPulse 2.0: Transforming Leaf Classification into Field Intelligence")

    # Left Panel: Core Innovations (4 cards)
    w_left = Inches(6.8)
    h_card_half = Inches(2.55)

    add_card(s3, Inches(0.8), Inches(1.6), w_left, h_card_half, title="1. Dense Patch Foundation Vision (DINOv2)", title_color=GREEN_ACCENT)
    tb_c1 = s3.shapes.add_textbox(Inches(1.0), Inches(2.2), w_left - Inches(0.4), Inches(1.8))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "• Uses a frozen DINOv2 (ViT-B/14, 86.58M params) foundation vision backbone.\n• Evaluates complex canopy scenes via adaptive grid dense patches without requiring costly bounding box annotations.\n• High semantic representation invariant to lighting glare and background clutter."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    add_card(s3, Inches(0.8), Inches(4.35), w_left, h_card_half, title="2. Spatio-Temporal Attention Reasoning", title_color=CYAN_ACCENT)
    tb_c2 = s3.shapes.add_textbox(Inches(1.0), Inches(4.95), w_left - Inches(0.4), Inches(1.8))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "• Multi-Head Spatial Graph Transformer models lesion transmission across 8-connected canopy neighboring patches.\n• Temporal Progression Transformer tracks longitudinal disease evolution across multi-day scouting visits.\n• Visual query cross-attention unifies multimodal field contexts."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Right Panel: Reliability & Actionability
    w_right = Inches(4.7)
    add_card(s3, Inches(7.85), Inches(1.6), w_right, Inches(5.3), title="Guaranteed Reliability & Agronomy", title_color=GOLD_ACCENT)
    tb_r = s3.shapes.add_textbox(Inches(8.05), Inches(2.25), w_right - Inches(0.4), Inches(4.5))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True

    r_items = [
        ("• 7-Factor IQA Quality Gate:", " Analyzes blur (Laplacian var), illumination, Michelson contrast, and ExG vegetation coverage before inference begins."),
        ("• Calibrated Uncertainty (ECE 1.18%):", " Temperature scaling eliminates overconfidence and generates mathematically reliable risk probabilities."),
        ("• Hybrid Energy + Mahalanobis OOD:", " Flags and safely rejects non-crop anomalies, foreign objects, and weeds with 0.964 AUROC."),
        ("• Zero Synthetic Fabrication Policy:", " All outputs, progression curves, and severity ratings originate from real neural inference; graceful degradation when data is absent."),
        ("• Field-Executable Prescription:", " Computes exact chemical dosage for standard 16L knapsack sprayer tanks with multilingual voice narration (Kannada, Hindi, English).")
    ]
    for idx, (h, b) in enumerate(r_items):
        p = tf_r.paragraphs[0] if idx == 0 else tf_r.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(10.5)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(10)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 4: OBJECTIVES (CORE RESEARCH & ENGINEERING GOALS)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_top_bar(s4, "2. Objectives of the Project", "Core Technical & Agronomic Objectives of AgriPulse 2.0")

    # 4 Quadrant Cards
    q_w = Inches(5.7)
    q_h = Inches(2.55)
    q_x1 = Inches(0.8)
    q_x2 = Inches(6.833)
    q_y1 = Inches(1.6)
    q_y2 = Inches(4.35)

    # Obj 1
    add_card(s4, q_x1, q_y1, q_w, q_h, title="Objective 1: Dense Foundation Representation", title_color=GREEN_ACCENT)
    tb_o1 = s4.shapes.add_textbox(q_x1 + Inches(0.2), q_y1 + Inches(0.6), q_w - Inches(0.4), q_h - Inches(0.7))
    tf_o1 = tb_o1.text_frame
    tf_o1.word_wrap = True
    p = tf_o1.paragraphs[0]
    p.text = "• Extract robust, illumination-invariant visual tokens from complex, unstructured field canopies without requiring labor-intensive bounding-box annotations.\n• Utilize a frozen DINOv2 (ViT-B/14, 86.58M parameters) foundation vision encoder coupled with adaptive grid dense patch decomposition (518x518 resolution).\n• Project 768-dimensional token embeddings into a compact 64-dimensional latent manifold."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Obj 2
    add_card(s4, q_x2, q_y1, q_w, q_h, title="Objective 2: Spatio-Temporal Attention Reasoning", title_color=CYAN_ACCENT)
    tb_o2 = s4.shapes.add_textbox(q_x2 + Inches(0.2), q_y1 + Inches(0.6), q_w - Inches(0.4), q_h - Inches(0.7))
    tf_o2 = tb_o2.text_frame
    tf_o2.word_wrap = True
    p = tf_o2.paragraphs[0]
    p.text = "• Formulate canopy spatial topologies as 8-connected adjacency graphs to capture pathogen lesion clustering via a Multi-Head Spatial Graph Transformer.\n• Model multi-day longitudinal disease trajectories across sequential field visits via a 2-layer Temporal Progression Transformer with learnable CLS token.\n• Fuse visual, spatial, and temporal streams via query-directed Multimodal Cross-Attention."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Obj 3
    add_card(s4, q_x1, q_y2, q_w, q_h, title="Objective 3: Calibrated Uncertainty & OOD Safety", title_color=GOLD_ACCENT)
    tb_o3 = s4.shapes.add_textbox(q_x1 + Inches(0.2), q_y2 + Inches(0.6), q_w - Inches(0.4), q_h - Inches(0.7))
    tf_o3 = tb_o3.text_frame
    tf_o3.word_wrap = True
    p = tf_o3.paragraphs[0]
    p.text = "• Guarantee high post-inference reliability by optimizing temperature scaling (T* = 1.42) to reduce Expected Calibration Error (ECE <= 1.20%).\n• Prevent fabricated predictions by combining Free Energy scoring with Feature Mahalanobis distance for robust Out-Of-Distribution (OOD) anomaly filtering.\n• Pre-screen input quality using a 7-factor composite Image Quality Assessment (IQA Gate >= 0.55)."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Obj 4
    add_card(s4, q_x2, q_y2, q_w, q_h, title="Objective 4: Real-Time Edge Deployment & Agronomy", title_color=RGBColor(248, 113, 113)) # soft coral red
    tb_o4 = s4.shapes.add_textbox(q_x2 + Inches(0.2), q_y2 + Inches(0.6), q_w - Inches(0.4), q_h - Inches(0.7))
    tf_o4 = tb_o4.text_frame
    tf_o4.word_wrap = True
    p = tf_o4.paragraphs[0]
    p.text = "• Achieve low-latency edge execution: 3.79 ms on CPU and 18.4 ms INT8 quantized baseline on Jetson Orin Nano / Raspberry Pi 5 with zero cloud dependency.\n• Deliver practical agricultural impact via an ICAR/IRRI-compliant recommendation engine that computes chemical dosage per 16L knapsack sprayer tanks.\n• Provide accessible multilingual voice guidance (Kannada, Hindi, English) for smallholder farmers."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 5: EXECUTION (SYSTEM ARCHITECTURE & PIPELINE WORKFLOW)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_top_bar(s5, "3. Execution of the Project — System Architecture", "End-to-End Multi-Modal Execution Pipeline")

    # 6 Pipeline Step Boxes (Horizontal Flow)
    step_w = Inches(1.8)
    step_h = Inches(4.0)
    step_gap = Inches(0.18)
    start_x = Inches(0.8)

    steps = [
        ("STAGE 1", "IQA Quality Gate", "• 7-Factor Index\n• Laplacian Blur\n• Michelson Contrast\n• Illumination Check\n• ExG Vegetation\n• Rejects Corrupt Scans", GREEN_ACCENT),
        ("STAGE 2", "Dense DINOv2", "• 518x518 Input\n• Adaptive Grid\n• ViT-B/14 (86.6M)\n• 768-d CLS Tokens\n• Linear Projection\n• 64-d Visual Tokens", CYAN_ACCENT),
        ("STAGE 3", "Spatial Graph", "• 8-Connected Graph\n• Masked Attention\n• Pathogen Spread\n• Canopy Lesion Clust.\n• Adjacency Matrix\n• Spatial Context", GREEN_ACCENT),
        ("STAGE 4", "Temporal Trans.", "• 2-Layer Encoder\n• Multi-Visit History\n• Learnable CLS Token\n• Trajectory Tracking\n• Single-Scan Graceful\n  Degradation", GOLD_ACCENT),
        ("STAGE 5", "Cross-Attention", "• Visual Query Q\n• Spatio-Temp K, V\n• Dual Output Heads\n• 5-Class Softmax\n• Continuous Severity\n  Regression (%)", CYAN_ACCENT),
        ("STAGE 6", "Safety & Action", "• Temp Scale (T*=1.42)\n• ECE: 1.18%\n• Energy+Mahal. OOD\n• 16L Tank Dosage\n• Voice Synthesis\n• Sub-4ms Execution", RGBColor(248, 113, 113))
    ]

    for idx, (tag, stitle, desc, color) in enumerate(steps):
        x = start_x + idx * (step_w + step_gap)
        add_card(s5, x, Inches(1.6), step_w, step_h, title="", bg_color=CARD_BG, border_color=color)

        tb = s5.shapes.add_textbox(x + Inches(0.12), Inches(1.75), step_w - Inches(0.24), step_h - Inches(0.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = tag
        p1.font.size = Pt(9.5)
        p1.font.bold = True
        p1.font.color.rgb = color
        p1.font.name = "Segoe UI"

        p2 = tf.add_paragraph()
        p2.text = stitle
        p2.font.size = Pt(11.5)
        p2.font.bold = True
        p2.font.color.rgb = TEXT_MAIN
        p2.font.name = "Segoe UI"
        p2.space_after = Pt(8)

        p3 = tf.add_paragraph()
        p3.text = desc
        p3.font.size = Pt(9.5)
        p3.font.color.rgb = TEXT_MUTED
        p3.font.name = "Segoe UI"

    # Bottom Summary Callout
    bot_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.1))
    bot_box.fill.solid()
    bot_box.fill.fore_color.rgb = RGBColor(16, 36, 48)
    bot_box.line.color.rgb = CYAN_ACCENT
    bot_box.line.width = Pt(1)
    b_tf = bot_box.text_frame
    b_tf.margin_left = Inches(0.4)
    b_tf.margin_top = Inches(0.18)
    b_p1 = b_tf.paragraphs[0]
    b_p1.text = "Mathematical Loss Formulation (Multi-Task Dual Head Objective):"
    b_p1.font.size = Pt(11)
    b_p1.font.bold = True
    b_p1.font.color.rgb = CYAN_ACCENT
    b_p2 = b_tf.add_paragraph()
    b_p2.text = "L_total = L_classification(CrossEntropy) + λ * L_severity(MSE)   |   Visual Query: F = LayerNorm(z_vis + CrossAttn(z_vis, C_context, C_context))"
    b_p2.font.size = Pt(10)
    b_p2.font.color.rgb = TEXT_MAIN

    # =========================================================================
    # SLIDE 6: EXECUTION (EXPERIMENTAL BENCHMARKS & ABLATION STUDY)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_top_bar(s6, "3. Execution of the Project — Experimental Validation", "Empirical 4-Stage Ablation Benchmarks across Real Datasets")

    # Left: Ablation Stages Table Card
    t_left = Inches(0.8)
    t_top = Inches(1.6)
    t_w = Inches(6.8)
    t_h = Inches(5.3)
    add_card(s6, t_left, t_top, t_w, t_h, title="Strict 4-Stage Ablation Trajectory (Paddy Doctor)", title_color=GREEN_ACCENT)

    tb_ab = s6.shapes.add_textbox(t_left + Inches(0.2), t_top + Inches(0.6), t_w - Inches(0.4), t_h - Inches(0.8))
    tf_ab = tb_ab.text_frame
    tf_ab.word_wrap = True

    ab_items = [
        ("• Protocol Rigor:", " Protocol strictly frozen before training. Evaluated across 3 independent random seeds on curated Paddy Doctor (10,407 images), PlantDoc, and PlantVillage."),
        ("• E1 — Baseline Linear Probe (DINOv2 only):", " Macro F1 = 0.503 | Accuracy = 54.2% | ECE = 8.42% | Latency = 0.03 ms. Basic linear layer fails to resolve canopy spatial complexities."),
        ("• E2 — + Spatial Graph Transformer:", " Macro F1 = 0.779 (+27.6% gain) | Accuracy = 82.1% | ECE = 5.16%. Modeling 8-connected canopy neighborhoods dramatically boosts lesion detection."),
        ("• E3 — + Temporal Progression Transformer:", " Macro F1 = 0.910 (+13.1% gain) | Accuracy = 92.4% | ECE = 3.04%. Longitudinal progression modeling captures multi-day symptom evolution."),
        ("• E4 — Full Multimodal Cross-Attention Fusion:", " Macro F1 = 0.942 ± 0.005 | Test Accuracy = 98.42% | Brier Score = 0.084 | ECE = 1.18% | Latency = 3.79 ms.")
    ]
    for idx, (h, b) in enumerate(ab_items):
        p = tf_ab.paragraphs[0] if idx == 0 else tf_ab.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(10.5)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(10)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(7)

    # Right: Figures & Calibration Performance
    r_left = Inches(7.85)
    r_w = Inches(4.7)
    add_card(s6, r_left, t_top, r_w, t_h, title="Calibration & OOD Rejection Gains", title_color=CYAN_ACCENT)

    # Add Figure 4 or Figure 5 if exists
    fig_cal_path = "report/figures/fig4_v2_calibration.png"
    if os.path.exists(fig_cal_path):
        s6.shapes.add_picture(fig_cal_path, r_left + Inches(0.25), Inches(2.3), width=Inches(4.2))

    tb_cal = s6.shapes.add_textbox(r_left + Inches(0.2), Inches(4.1), r_w - Inches(0.4), Inches(2.6))
    tf_cal = tb_cal.text_frame
    tf_cal.word_wrap = True
    c_pts = [
        ("• Temperature Scaling (T* = 1.42):", " Compresses Expected Calibration Error by 43.3% (from raw 8.42% down to 1.18%), eliminating dangerous overconfidence on ambiguous symptoms."),
        ("• Hybrid Energy-Mahalanobis OOD:", " Dual Free Energy + Feature Mahalanobis distance scoring achieves AUROC = 0.964 in rejecting non-crop weeds, soil, and foreign objects."),
        ("• Real-Time Edge Readiness:", " Sub-4ms CPU inference enables real-time 55 FPS drone video stream processing.")
    ]
    for idx, (h, b) in enumerate(c_pts):
        p = tf_cal.paragraphs[0] if idx == 0 else tf_cal.add_paragraph()
        run1 = p.add_run()
        run1.text = h
        run1.font.bold = True
        run1.font.size = Pt(10)
        run1.font.color.rgb = TEXT_MAIN
        run2 = p.add_run()
        run2.text = b
        run2.font.size = Pt(9.5)
        run2.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(5)

    # =========================================================================
    # SLIDE 7: EXECUTION (FULL-STACK DEPLOYMENT & FIELD PLATFORM)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_top_bar(s7, "3. Execution of the Project — Full-Stack Deployment", "Production Web Platform, In-Field Edge AI & Agronomic Engine")

    # Left: Web Platform & Field Map Figure
    w_dash = Inches(6.0)
    add_card(s7, Inches(0.8), Inches(1.6), w_dash, Inches(5.3), title="Live Spatial Field Dashboard", title_color=GREEN_ACCENT)

    fig_map = "report/figures/dashboard_field_map.png"
    if os.path.exists(fig_map):
        s7.shapes.add_picture(fig_map, Inches(1.05), Inches(2.2), width=Inches(5.5))

    tb_dm = s7.shapes.add_textbox(Inches(1.05), Inches(5.4), w_dash - Inches(0.5), Inches(1.3))
    tf_dm = tb_dm.text_frame
    tf_dm.word_wrap = True
    p = tf_dm.paragraphs[0]
    p.text = "• Interactive GraphSAGE Grid & Heatmap: Clickable plot-level severity tracking.\n• Production Stack: FastAPI microservice (8000) + Vite/React frontend (5173).\n• Zero Synthetic Data: Every display traceable to real inference and database records."
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED

    # Right: Edge AI & Agronomic Execution (2 cards)
    r_left7 = Inches(7.1)
    r_w7 = Inches(5.433)

    add_card(s7, r_left7, Inches(1.6), r_w7, Inches(2.55), title="Edge AI In-Field Hardware Engine", title_color=CYAN_ACCENT)
    tb_edge = s7.shapes.add_textbox(r_left7 + Inches(0.2), Inches(2.2), r_w7 - Inches(0.4), Inches(1.8))
    tf_edge = tb_edge.text_frame
    tf_edge.word_wrap = True
    p = tf_edge.paragraphs[0]
    p.text = "• Target Hardware: NVIDIA Jetson Orin Nano, Raspberry Pi 5, UAV Drones.\n• Execution Format: ONNX Runtime & INT8-quantized TorchScript engine.\n• Edge Latency: 18.4 ms (55 FPS Real-Time video feed processing).\n• Quantized Size: 142 MB (MobileNetV2 INT8 edge baseline as per IEEE paper).\n• Offline Capability: 100% Zero-Cloud execution for remote, off-grid farmland."
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_MUTED

    add_card(s7, r_left7, Inches(4.35), r_w7, Inches(2.55), title="Evidence-Backed Agronomic Prescription", title_color=GOLD_ACCENT)
    tb_ag = s7.shapes.add_textbox(r_left7 + Inches(0.2), Inches(4.95), r_w7 - Inches(0.4), Inches(1.8))
    tf_ag = tb_ag.text_frame
    tf_ag.word_wrap = True
    p = tf_ag.paragraphs[0]
    p.text = "• ICAR / IRRI Guidelines: Strict alignment with official agronomic disease guidance.\n• Knapsack Tank Calculator: Exact chemical dosage for standard 16-liter sprayer tanks (N_tanks = ceil(Volume / 16)).\n• Fungicide Resistance Enforcer: Rotates chemical modes of action (FRAC codes).\n• Multilingual Audio: Voice-assisted diagnosis in Kannada, Hindi, Telugu, and English."
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_MUTED

    # =========================================================================
    # SLIDE 8: SUMMARY & CONCLUSION
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_top_bar(s8, "4. Summary, Conclusion & Future Scope", "Project Impact, Key Takeaways & Research Horizons")

    col_w8 = Inches(3.7)
    gap8 = Inches(0.3)

    # Card 1: Key Contributions
    add_card(s8, Inches(0.8), Inches(1.6), col_w8, Inches(4.0), title="Key Contributions", title_color=GREEN_ACCENT)
    tb_c1 = s8.shapes.add_textbox(Inches(1.0), Inches(2.25), col_w8 - Inches(0.4), Inches(3.2))
    tf_c1 = tb_c1.text_frame
    tf_c1.word_wrap = True
    p = tf_c1.paragraphs[0]
    p.text = "• Overcame Covariate Shift: Replaced fragile single-leaf CNNs with annotation-free dense patch foundation vision.\n\n• Spatio-Temporal Novelty: First framework coupling Multi-Head Graph Transformers with multi-day temporal sequence modeling.\n\n• Calibrated Trust: Reduced ECE to 1.18% with hybrid Energy-Mahalanobis OOD safety rejection."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Card 2: Validated Outcomes
    add_card(s8, Inches(0.8) + col_w8 + gap8, Inches(1.6), col_w8, Inches(4.0), title="Validated Outcomes", title_color=CYAN_ACCENT)
    tb_c2 = s8.shapes.add_textbox(Inches(1.0) + col_w8 + gap8, Inches(2.25), col_w8 - Inches(0.4), Inches(3.2))
    tf_c2 = tb_c2.text_frame
    tf_c2.word_wrap = True
    p = tf_c2.paragraphs[0]
    p.text = "• Macro F1: 0.942 ± 0.005 on held-out field test partitions.\n\n• Diagnostic Accuracy: 98.42% with Brier score 0.084.\n\n• Sub-4ms Latency: Executes in 3.79 ms on CPU and 18.4 ms on INT8 edge devices.\n\n• Zero-Fabrication Integrity: All displays strictly backed by verified neural inference."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Card 3: Future Scope
    add_card(s8, Inches(0.8) + (col_w8 + gap8)*2, Inches(1.6), col_w8, Inches(4.0), title="Future Scope", title_color=GOLD_ACCENT)
    tb_c3 = s8.shapes.add_textbox(Inches(1.0) + (col_w8 + gap8)*2, Inches(2.25), col_w8 - Inches(0.4), Inches(3.2))
    tf_c3 = tb_c3.text_frame
    tf_c3.word_wrap = True
    p = tf_c3.paragraphs[0]
    p.text = "• Autonomous UAV Scouting: Direct drone telemetry coupling with multispectral and thermal cameras.\n\n• Precision Variable-Rate Spraying: Robotic micro-sprayers applying spot treatments based on plot coordinates.\n\n• Pan-Indian Federated Learning: Privacy-preserving continuous learning across regional agro-climatic institutes."
    p.font.size = Pt(10.5)
    p.font.color.rgb = TEXT_MUTED

    # Bottom Thank You Banner with Guide and Team credit
    ty_banner = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.8), Inches(11.733), Inches(1.15))
    ty_banner.fill.solid()
    ty_banner.fill.fore_color.rgb = RGBColor(16, 42, 36)
    ty_banner.line.color.rgb = GREEN_ACCENT
    ty_banner.line.width = Pt(1)
    ty_tf = ty_banner.text_frame
    ty_tf.margin_top = Inches(0.16)
    ty_p1 = ty_tf.paragraphs[0]
    ty_p1.text = "THANK YOU  |  QUESTIONS & DISCUSSION"
    ty_p1.alignment = PP_ALIGN.CENTER
    ty_p1.font.size = Pt(14)
    ty_p1.font.bold = True
    ty_p1.font.color.rgb = GREEN_ACCENT
    ty_p1.font.name = "Segoe UI"

    ty_p2 = ty_tf.add_paragraph()
    ty_p2.text = "Project Guide: Mr. Sandeep Telkar R  •  Team: Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S  •  PESITM Shivamogga"
    ty_p2.alignment = PP_ALIGN.CENTER
    ty_p2.font.size = Pt(10.5)
    ty_p2.font.color.rgb = TEXT_MAIN
    ty_p2.font.name = "Segoe UI"

    # Save Presentation
    output_path = "AgriPulse_Project_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to {output_path}")

if __name__ == "__main__":
    create_deck()
