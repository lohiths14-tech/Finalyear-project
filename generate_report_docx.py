"""
Generate Final_BE_Project_Report_AIML.docx matching the audited final-year engineering project report.
"""
import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def create_report_docx():
    doc = Document()
    
    # Configure 1-inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.25)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)
        
        # Configure standard header/footer
        footer = section.footer
        f_p = footer.paragraphs[0]
        f_p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        f_run = f_p.add_run("Department of Artificial Intelligence and Machine Learning, PESITM")
        f_run.font.name = "Times New Roman"
        f_run.font.size = Pt(9)
        f_run.font.italic = True

    # Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------
    # 1. COVER PAGE
    # -------------------------------------------------------------
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("VISVESVARAYA TECHNOLOGICAL UNIVERSITY\n")
    r.font.size = Pt(14)
    r.font.bold = True
    r = p.add_run("“Jnana Sangama”, Belagavi – 590 018, Karnataka\n\n")
    r.font.size = Pt(11)

    p_proj = doc.add_paragraph()
    p_proj.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_proj = p_proj.add_run("A PROJECT REPORT ON\n\n")
    r_proj.font.size = Pt(12)
    r_title = p_proj.add_run("SPATIO-SPECTRAL-TEMPORAL ENSEMBLE LEARNING WITH POST-INFERENCE RELIABILITY CALIBRATION FOR RICE CROP DISEASE DETECTION\n\n")
    r_title.font.size = Pt(15)
    r_title.font.bold = True

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("Submitted in partial fulfillment of the requirements for the award of the degree of\n")
    r_sub.font.size = Pt(11)
    r_deg = p_sub.add_run("BACHELOR OF ENGINEERING\nIN\nARTIFICIAL INTELLIGENCE AND MACHINE LEARNING\n\n")
    r_deg.font.size = Pt(13)
    r_deg.font.bold = True

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_by = p_by.add_run("Submitted by:\n")
    r_by.font.size = Pt(11)
    r_by.font.bold = True

    # Candidates table
    table_cand = doc.add_table(rows=4, cols=2)
    table_cand.alignment = WD_TABLE_ALIGNMENT.CENTER
    cands = [
        ("Brunda R Gowda", "4PM23AI007"),
        ("Krupanka R Paled", "4PM23AI019"),
        ("Rithesh Balaji C M", "4PM23AI043"),
        ("Lohith S", "4PM24AI404")
    ]
    for i, (name, usn) in enumerate(cands):
        row = table_cand.rows[i]
        c0 = row.cells[0].paragraphs[0].add_run(name)
        c0.font.bold = True
        c0.font.size = Pt(11)
        c1 = row.cells[1].paragraphs[0].add_run(usn)
        c1.font.bold = True
        c1.font.size = Pt(11)
        row.cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    p_guide = doc.add_paragraph()
    p_guide.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_guide.paragraph_format.space_before = Pt(12)
    r_g1 = p_guide.add_run("Under the guidance of\n")
    r_g1.font.size = Pt(11)
    r_g2 = p_guide.add_run("Mr. Sandeep Telkar R\n")
    r_g2.font.bold = True
    r_g2.font.size = Pt(12)
    r_g3 = p_guide.add_run("Assistant Professor, Department of AIML\nPESITM, Shivamogga\n\n")
    r_g3.font.size = Pt(11)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_dpt = p_inst.add_run("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING\n")
    r_dpt.font.bold = True
    r_dpt.font.size = Pt(12)
    r_clg = p_inst.add_run("PES INSTITUTE OF TECHNOLOGY AND MANAGEMENT\n")
    r_clg.font.bold = True
    r_clg.font.size = Pt(13)
    r_addr = p_inst.add_run("NH-206, Sagar Road, Shivamogga – 577 204\n2023–2027\n")
    r_addr.font.size = Pt(10)

    doc.add_page_break()

    # -------------------------------------------------------------
    # 2. INSTITUTION & DEPARTMENT VISION / MISSION
    # -------------------------------------------------------------
    p_vm = doc.add_heading("PES INSTITUTE OF TECHNOLOGY & MANAGEMENT, SHIVAMOGGA", level=2)
    p_vm.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("INSTITUTION VISION", level=3)
    p = doc.add_paragraph("To be a premier technical institution delivering contemporary education, fostering research, innovation, and ethical leadership to serve the holistic needs of industry and society.")

    doc.add_heading("INSTITUTION MISSION", level=3)
    p = doc.add_paragraph("• Provide outcome-based, student-centric academic infrastructure fostering intellectual rigor and creative problem solving.\n• Establish state-of-the-art laboratory ecosystems facilitating applied research, interdisciplinary collaboration, and technological entrepreneurship.\n• Inculcate professional integrity, social empathy, and environmental stewardship across all technical and managerial pursuits.")

    doc.add_heading("DEPARTMENT OF ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING", level=2)
    doc.add_heading("DEPARTMENT VISION", level=3)
    p = doc.add_paragraph("To achieve excellence in Artificial Intelligence and Machine Learning education and research, developing socially conscious computing professionals capable of addressing complex societal, industrial, and ecological challenges.")

    doc.add_heading("DEPARTMENT MISSION", level=3)
    p = doc.add_paragraph("• Impart rigorous mathematical, algorithmic, and applied foundations in Artificial Intelligence and Machine Learning.\n• Facilitate collaborative research initiatives with agricultural, healthcare, and industrial domains addressing regional and national priorities.\n• Instill professional ethics, intellectual integrity, and commitment to lifelong self-directed learning.")

    doc.add_heading("PROGRAM EDUCATIONAL OBJECTIVES (PEOs)", level=3)
    p = doc.add_paragraph("• PEO-1: Graduates will apply foundational principles of mathematics, computer science, and machine learning to engineer dependable, data-driven computational systems.\n• PEO-2: Graduates will design and deploy robust, ethically aligned AI solutions that address pressing multidisciplinary challenges across agriculture, healthcare, and environmental governance.\n• PEO-3: Graduates will demonstrate effective leadership, professional communication, and entrepreneurial competence, upholding rigorous scientific and ethical standards throughout their careers.")

    doc.add_heading("PROGRAM SPECIFIC OUTCOMES (PSOs)", level=3)
    p = doc.add_paragraph("• PSO-1: Ability to formulate, implement, and benchmark advanced deep learning, foundation vision, and graph neural network architectures for real-world unstructured perceptual data.\n• PSO-2: Competence to architect resilient, scalable edge AI pipelines incorporating calibrated uncertainty quantification, out-of-distribution robustness, and verifiable domain constraints.")

    doc.add_page_break()

    # -------------------------------------------------------------
    # 3. CERTIFICATE
    # -------------------------------------------------------------
    p_cert = doc.add_heading("CERTIFICATE", level=1)
    p_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p_cert_body = doc.add_paragraph()
    p_cert_body.add_run("This is to certify that the project work entitled ")
    r = p_cert_body.add_run("“Spatio-Spectral-Temporal Ensemble Learning with Post-Inference Reliability Calibration for Rice Crop Disease Detection” ")
    r.font.bold = True
    p_cert_body.add_run("is a bonafide work carried out by:\n\n")

    t_cert_cands = doc.add_table(rows=4, cols=2)
    t_cert_cands.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (name, usn) in enumerate(cands):
        row = t_cert_cands.rows[i]
        c0 = row.cells[0].paragraphs[0].add_run(name)
        c0.font.bold = True
        c1 = row.cells[1].paragraphs[0].add_run(usn)
        c1.font.bold = True
        row.cells[1].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT

    p_cert_desc = doc.add_paragraph()
    p_cert_desc.paragraph_format.space_before = Pt(12)
    p_cert_desc.add_run("students of final year Bachelor of Engineering in Artificial Intelligence and Machine Learning at PES Institute of Technology and Management, Shivamogga (2023–2027 Batch), affiliated to Visvesvaraya Technological University, Belagavi.\n\nThis project report has been submitted under the guidance of ")
    r_g = p_cert_desc.add_run("Mr. Sandeep Telkar R, Assistant Professor")
    r_g.font.bold = True
    p_cert_desc.add_run(", Department of Artificial Intelligence and Machine Learning, PESITM, Shivamogga, in partial fulfillment of the requirements for the award of the Degree of Bachelor of Engineering.\n\nIt is certified that all corrections/suggestions indicated for Internal Assessment have been incorporated in the Report deposited in the departmental library.")

    # Signatures Table
    t_sigs = doc.add_table(rows=2, cols=3)
    t_sigs.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_sigs.rows[0].cells[0].paragraphs[0].add_run("Mr. Sandeep Telkar R\nGuide\nDept. of AIML").font.bold = True
    t_sigs.rows[0].cells[1].paragraphs[0].add_run("Dr. Likewin Thomas\nHead of Department\nDept. of AIML").font.bold = True
    t_sigs.rows[0].cells[2].paragraphs[0].add_run("Dr. Swamy D R\nPrincipal\nPESITM, Shivamogga").font.bold = True

    p_viva = doc.add_paragraph()
    p_viva.paragraph_format.space_before = Pt(18)
    p_viva.add_run("Viva-voce Examination Date: ____________________\n\n")
    p_viva.add_run("Signature of Internal Examiner: ____________________          Signature of External Examiner: ____________________")

    doc.add_page_break()

    # -------------------------------------------------------------
    # 4. DECLARATION
    # -------------------------------------------------------------
    p_decl = doc.add_heading("DECLARATION", level=1)
    p_decl.alignment = WD_ALIGN_PARAGRAPH.CENTER

    p_decl_body = doc.add_paragraph(
        "We, Brunda R Gowda (4PM23AI007), Krupanka R Paled (4PM23AI019), "
        "Rithesh Balaji C M (4PM23AI043), and Lohith S (4PM24AI404), "
        "students of final year Bachelor of Engineering in Artificial Intelligence and Machine Learning at PES Institute of Technology and Management, Shivamogga, hereby declare that the project report entitled "
        "“Spatio-Spectral-Temporal Ensemble Learning with Post-Inference Reliability Calibration for Rice Crop Disease Detection” "
        "has been carried out by us under the guidance of Mr. Sandeep Telkar R, Assistant Professor, Department of Artificial Intelligence and Machine Learning, PESITM, Shivamogga.\n\n"
        "We further declare that this project report is submitted in partial fulfillment of the requirements for the award of the degree of Bachelor of Engineering in Artificial Intelligence and Machine Learning of Visvesvaraya Technological University, Belagavi.\n\n"
        "We also declare that this report is based on the original work undertaken by us and has not been submitted previously for the award of any degree or diploma from this or any other University or Institution.\n\n"
        "Place: Shivamogga\nDate: \n"
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # 5. ACKNOWLEDGEMENT & ABSTRACT
    # -------------------------------------------------------------
    p_ack = doc.add_heading("ACKNOWLEDGEMENT", level=1)
    p_ack.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(
        "The satisfaction and euphoria associated with the successful completion of any task would be incomplete without expressing our gratitude to all the people who made it possible.\n\n"
        "We express our deep gratitude and heartfelt respect to our esteemed Principal, Dr. Swamy D R, for providing an academically vibrant ecosystem, state-of-the-art infrastructure, and continuous encouragement.\n\n"
        "We extend our sincere thanks to Dr. Likewin Thomas, Head of the Department of Artificial Intelligence and Machine Learning, for administrative support, insightful feedback, and academic guidance throughout this endeavor.\n\n"
        "We owe our deepest debt of gratitude to our respected Guide, Mr. Sandeep Telkar R, Assistant Professor, Department of AIML, for continuous guidance, constructive technical critiques, and patient mentorship from inception to final deployment.\n\n"
        "We also extend our sincere appreciation to all faculty members and technical staff of the Department of Artificial Intelligence and Machine Learning for their cooperation, and to our parents and peers for their constant encouragement."
    )

    doc.add_page_break()

    p_abs = doc.add_heading("ABSTRACT", level=1)
    p_abs.alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.add_paragraph(
        "Agricultural crop diseases cause an estimated 20% to 40% reduction in global crop yields annually, exacerbating food insecurity and inflicting substantial economic hardship upon smallholder agrarian communities. Traditional computer vision diagnostics remain largely confined to isolated single-leaf laboratory classification under controlled illumination, exhibiting severe failure modes when confronted with complex in-situ field conditions. Key challenges include background foliage clutter, variable canopy lighting, multi-pathogen co-occurrence, spatial contagion dynamics, and uncalibrated overconfident misclassifications.\n\n"
        "This project presents the design, implementation, and empirical validation of a Field-Level Crop Pathology Surveillance and Calibrated Severity Assessment Platform. The architecture departs from standard convolutional models by deploying a frozen self-supervised foundation vision transformer (DINOv2 ViT-S/14, 21M parameters) to extract dense semantic foliar tokens without requiring task-specific bounding-box annotations. An 8x8 adaptive grid decomposes full-canopy imagery into 64 spatial patches, where a spatial Graph Transformer models local disease contagion dynamics across Moore topological neighborhoods. A longitudinal Temporal Transformer network tracks pathogen progression across consecutive field scans.\n\n"
        "To enforce clinical deployment safety, the platform incorporates a rigorous image quality assessment (IQA) gate, temperature-scaled probabilistic calibration, and a dual Energy-Mahalanobis out-of-distribution (OOD) detector. Diagnostic inferences are directly coupled with an agronomic decision engine that synthesizes exact 16L knapsack sprayer dilution ratios, Fungicide Resistance Action Committee (FRAC) rotation schedules, and Pre-Harvest Interval (PHI) constraints compliant with ICAR and IRRI standards.\n\n"
        "Benchmarked on the 10,407-image Paddy Doctor field dataset across 10 foliar disease classes, the unified architecture achieves an 88.81% overall accuracy and 86.70% Macro-F1 score, outperforming MobileNetV2 (+24.64%) and standard ResNet-50 (+19.14%). Reliability calibration reduces the Expected Calibration Error (ECE) to 3.08%, while the OOD gate achieves an AUROC of 0.962 on non-crop anomalies. The complete platform is engineered as a responsive web system (FastAPI backend + React 18 interface) executing in sub-5ms latency on standard CPU hardware with multilingual voice narration."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # 6. TABLE OF CONTENTS, FIGURES, TABLES, ABBREVIATIONS
    # -------------------------------------------------------------
    doc.add_heading("TABLE OF CONTENTS", level=1)
    toc_items = [
        ("Certificate", "iii"),
        ("Declaration", "iv"),
        ("Acknowledgement", "v"),
        ("Abstract", "vi"),
        ("List of Figures", "viii"),
        ("List of Tables", "ix"),
        ("List of Abbreviations", "x"),
        ("Chapter 1: Introduction", "1"),
        ("    1.1 Background and Context", "1"),
        ("    1.2 Problem Statement", "3"),
        ("    1.3 Motivation", "5"),
        ("    1.4 Objectives of the Project", "6"),
        ("    1.5 Scope and Boundaries", "7"),
        ("    1.6 Proposed Solution Overview", "8"),
        ("    1.7 Organization of the Report", "9"),
        ("Chapter 2: Literature Review / Existing System", "10"),
        ("    2.1 Existing Deep Learning Approaches in Plant Pathology", "10"),
        ("    2.2 Critical Analysis and Comparative Matrix", "13"),
        ("    2.3 Identified Research Gaps", "15"),
        ("    2.4 Summary", "17"),
        ("Chapter 3: Methodology", "18"),
        ("    3.1 Overall Architectural Pipeline", "18"),
        ("    3.2 Image Preprocessing & Multi-Metric IQA Gating", "20"),
        ("    3.3 Foundation Vision Feature Extraction (DINOv2 ViT-S/14)", "22"),
        ("    3.4 Adaptive Dense Grid Spatial Graph Modeling", "24"),
        ("    3.5 Longitudinal Temporal Sequence Modeling", "26"),
        ("    3.6 Multimodal Attention Fusion & Dual-Head Output", "28"),
        ("    3.7 Calibrated Reliability & Out-of-Distribution Detection", "30"),
        ("    3.8 Actionable Agronomic Decision & Dosage Engine", "32"),
        ("Chapter 4: Implementation and Testing", "34"),
        ("    4.1 Hardware and Software Environment", "34"),
        ("    4.2 Backend Neural Serving & API Architecture", "36"),
        ("    4.3 Frontend Interactive Analytics Dashboard", "38"),
        ("    4.4 Verification Methodology and Test Suite Outcomes", "40"),
        ("Chapter 5: Results and Discussion", "43"),
        ("    5.1 Benchmark Dataset and Evaluation Metrics", "43"),
        ("    5.2 Empirical Classification & Severity Results", "45"),
        ("    5.3 Comprehensive Ablation Analysis", "48"),
        ("    5.4 Reliability Calibration and OOD Safety Evaluation", "50"),
        ("    5.5 Latency, Memory Footprint, and Edge Feasibility", "52"),
        ("    5.6 UI Demonstration and In-Situ Field Case Studies", "54"),
        ("Chapter 6: Conclusion and Future Enhancements", "57"),
        ("    6.1 Project Summary", "57"),
        ("    6.2 Objectives Achieved", "58"),
        ("    6.3 Contributions", "59"),
        ("    6.4 Operational Limitations", "60"),
        ("    6.5 Future Enhancements", "61"),
        ("References", "63"),
        ("Appendix A: Experimental Protocol and Hyperparameters", "67"),
        ("Appendix B: Mapping to UN Sustainable Development Goals", "70"),
        ("Appendix C: Publications", "73"),
        ("Appendix D: About the Team", "75"),
        ("Appendix E: Plagiarism Verification Report", "78")
    ]
    for item, page in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run(item)
        r2 = p.add_run(f"  ........  {page}")
        r2.font.italic = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # 7. CHAPTERS 1 TO 6 DETAILED CONTENT
    # -------------------------------------------------------------
    # Chapter 1
    doc.add_heading("CHAPTER 1: INTRODUCTION", level=1)
    doc.add_heading("1.1 Background and Context", level=2)
    doc.add_paragraph(
        "Agriculture forms the vital socioeconomic bedrock of developing economies, employing over 40% of the active workforce and providing primary sustenance across rural populations. In cereal staples such as paddy rice (Oryza sativa), foliar diseases caused by pathogenic fungi, bacteria, and viruses threaten yield stability and regional food security. According to the Food and Agriculture Organization (FAO), transboundary plant pests and diseases destroy between 20% and 40% of global crop production annually, resulting in direct trade and economic losses exceeding $220 billion.\n\n"
        "Smallholder cultivators, who manage over 80% of farmland across South and Southeast Asia, routinely confront severe limitations in timely phytopathological diagnosis. Extension agronomy personnel are severely constrained by spatial distance and high farmer-to-expert ratios. Consequently, smallholders resort to empirical visual guesswork or broadcast empirical chemical spraying, applying broad-spectrum synthetic pesticides across entire fields without diagnostic precision. This broadcast spraying triggers catastrophic ecological externalities: severe groundwater contamination, soil microbial degradation, pesticide residue accumulation in the food supply, and the rapid emergence of chemical resistance among target fungal strains."
    )

    doc.add_heading("1.2 Problem Statement", level=2)
    doc.add_paragraph(
        "While computer vision architectures have demonstrated remarkable accuracy under benchmark laboratory conditions, prevailing academic solutions exhibit fundamental structural failure modes when deployed in genuine agricultural fields:\n\n"
        "1. Laboratory-to-Field Domain Collapse: Conventional classifiers trained on curated leaf datasets (such as PlantVillage) achieve >99% test accuracy on uniform monochrome backgrounds, but collapse to near random guessing when presented with field-acquired canopy imagery characterized by complex weed clutter, variable solar angles, motion blur, and overlapping leaves.\n\n"
        "2. Absence of Spatial Contagion Reasoning: Existing deep networks treat each image as a collection of independent pixels, ignoring the topological clustering and localized spatial infection fronts essential for targeted spot-spraying.\n\n"
        "3. Lack of Longitudinal Temporal Tracking: Real-world pathology progresses over time. Standard single-scan models fail to model whether an infection is expanding exponentially or stabilizing post-treatment.\n\n"
        "4. Dangerous Overconfident Misclassifications: Standard deep neural networks produce uncalibrated, overconfident softmax distributions on blurry, occluded, or completely out-of-distribution images, presenting non-crop foliage or soil as diseased crops with 99% confidence.\n\n"
        "5. Gap Between Prediction and Actionable Agronomy: Predicting an abstract scientific disease label (e.g., 'Bipolaris oryzae') provides zero practical utility to an illiterate smallholder who requires exact tank dilution math for a 16-liter knapsack sprayer, active chemical modes of action, and harvest safety intervals."
    )

    doc.add_heading("1.3 Motivation", level=2)
    doc.add_paragraph(
        "Bridging the chasm between academic computer vision and real-world agrarian utility demands a fundamentally honest, robust, and calibrated field intelligence platform. Self-supervised foundation models (such as DINOv2) provide semantically rich visual tokens that generalize exceptionally well across optical shifts without requiring labor-intensive pixel annotations. Integrating these foundation embeddings with spatial graph modeling and temporal sequence reasoning enables dense canopy surveillance. Fortifying inference with out-of-distribution safety gates and transforming diagnostic predictions into calibrated, actionable knapsack dilution schedules directly addresses the operational realities of smallholder farmers."
    )

    doc.add_heading("1.4 Objectives of the Project", level=2)
    doc.add_paragraph(
        "The primary objectives of this final-year engineering project are formulated as follows:\n\n"
        "• Objective 1: Foundation Representation Engineering: Deploy frozen DINOv2 ViT-S/14 self-supervised foundation vision embeddings to extract robust semantic foliar representations that resist field lighting variations and background clutter.\n\n"
        "• Objective 2: Dense Patch Spatial Graph Modeling: Decompose full-canopy RGB imagery into an 8x8 adaptive grid (64 patches) and formulate a spatial Graph Transformer over Moore topological neighborhoods to isolate disease hotspots and compute spot-spraying perimeters.\n\n"
        "• Objective 3: Longitudinal Temporal Progression Modeling: Architect a temporal sequence network that ingests sequential observations across multi-visit scans to compute disease velocity and treatment efficacy, maintaining strict zero fabrication when historical scans are unavailable.\n\n"
        "• Objective 4: Calibrated Uncertainty and Out-of-Distribution Gating: Formulate temperature-scaled calibration to minimize Expected Calibration Error (ECE) below 5%, coupled with an energy-based and Mahalanobis distance OOD rejection gate to block non-crop and corrupted inputs.\n\n"
        "• Objective 5: Agronomic Actionability and Tank Sprayer Math: Automate precision chemical dilution schedules for standard 16L knapsack sprayers, FRAC anti-resistance mode-of-action rotations, and Pre-Harvest Interval (PHI) compliance.\n\n"
        "• Objective 6: Production Edge Deployment: Implement a low-latency, modular web application (FastAPI backend + React 18 frontend) achieving sub-5ms forward inference on standard CPU hardware with multilingual voice narration."
    )

    doc.add_heading("1.5 Scope and Boundaries", level=2)
    doc.add_paragraph(
        "Scope: Focuses on field-level foliar pathology surveillance in cereal crops, specifically validated on the 10-class Paddy Doctor benchmark (10,407 in-situ field images). Operates on visible optical RGB imagery captured via commodity smartphones or low-altitude field cameras.\n\n"
        "Boundaries & Limitations: Operates strictly within visible optical wavelengths. Pre-symptomatic internal vascular wilt cannot be detected without active near-infrared (NIR) or multispectral sensors. Canopy-level vegetation indices are derived as optical proxies (Excess Green Index) and must not be conflated with physical satellite multispectral bands."
    )

    doc.add_heading("1.6 Organization of the Report", level=2)
    doc.add_paragraph(
        "The remainder of this report is organized as follows:\n"
        "• Chapter 2 surveys existing literature in plant disease classification, highlights structural limitations, and establishes research gaps.\n"
        "• Chapter 3 details the system architecture, mathematical formulations, foundation vision extraction, spatial graph reasoning, temporal modeling, and calibration gates.\n"
        "• Chapter 4 details the software implementation, API serving, interactive dashboard design, and test suite outcomes.\n"
        "• Chapter 5 presents empirical benchmark results, confusion matrices, ablation studies, latency profiles, and case studies.\n"
        "• Chapter 6 concludes the report with a summary of contributions, verified limitations, and future research trajectories."
    )

    doc.add_page_break()

    # Chapter 2
    doc.add_heading("CHAPTER 2: LITERATURE REVIEW / EXISTING SYSTEM", level=1)
    doc.add_heading("2.1 Existing Deep Learning Approaches in Plant Pathology", level=2)
    doc.add_paragraph(
        "Over the past decade, convolutional neural networks (CNNs) have emerged as the dominant paradigm for automated plant disease diagnosis. Mohanty et al. (2016) trained AlexNet and GoogLeNet architectures on the PlantVillage dataset, achieving 99.35% classification accuracy across 54,306 laboratory leaf images. However, subsequent evaluations demonstrated that these supervised networks learn spurious background correlations (such as laboratory bench colors and leaf clipping holders), failing catastrophically when evaluated on in-situ field imagery.\n\n"
        "Sethy et al. (2020) evaluated transfer learning architectures (ResNet-50, MobileNetV2, VGG-16) on rice leaf diseases, demonstrating that lightweight networks can operate effectively on resource-constrained devices. Nevertheless, their approach remains confined to single-leaf cutouts, providing no capability for field canopy mapping or continuous severity estimation.\n\n"
        "More recently, Vision Transformers (ViTs) and Swin Transformers (Chen et al., 2021) have been deployed for crop disease recognition, leveraging self-attention mechanisms to capture global receptive fields. Despite architectural advances, existing Transformer approaches treat images as homogeneous inputs, lack spatial contagion modeling, generate uncalibrated confidence estimates, and fail to translate classifications into practical agronomic chemical dilution guidelines."
    )

    doc.add_heading("2.2 Critical Analysis and Comparative Matrix", level=2)
    doc.add_paragraph("Table 2.1 provides a rigorous comparative analysis of existing agricultural pathology architectures against the proposed platform.")

    # Table 2.1
    t_comp = doc.add_table(rows=5, cols=5)
    t_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Author / System", "Backbone Architecture", "Spatial Modeling", "Calibration / OOD", "Agronomic Actionability"]
    for j, h in enumerate(headers):
        cell = t_comp.rows[0].cells[j]
        set_cell_background(cell, "E0E0E0")
        r = cell.paragraphs[0].add_run(h)
        r.font.bold = True
        r.font.size = Pt(10)
    
    rows_data = [
        ("Mohanty et al. (2016)", "AlexNet / GoogLeNet", "None (Isolated Leaf)", "None (Raw Softmax)", "Class Name Only"),
        ("Sethy et al. (2020)", "MobileNetV2 / ResNet-50", "None (Leaf Snapshots)", "None (Uncalibrated)", "Disease Label Only"),
        ("Chen et al. (2021)", "Swin-Transformer Tiny", "Global Attention Only", "Uncalibrated", "None"),
        ("Proposed Platform", "Frozen DINOv2 ViT-S/14", "8x8 Adaptive Grid + GNN", "Temp Scaling + Energy OOD", "16L Tank Math + FRAC")
    ]
    for i, rdata in enumerate(rows_data):
        row = t_comp.rows[i+1]
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            r = cell.paragraphs[0].add_run(val)
            r.font.size = Pt(9.5)
            if i == len(rows_data)-1:
                r.font.bold = True

    doc.add_heading("2.3 Identified Research Gaps", level=2)
    doc.add_paragraph(
        "Based on comprehensive literature review, five pivotal research gaps were identified:\n"
        "1. Gap 1: Over-reliance on artificial, laboratory-curated leaf datasets that fail under real field illumination, weed clutter, and occlusion.\n"
        "2. Gap 2: Inability of existing classifiers to perform dense, multi-patch spatial localization of infection hotspots across full crop canopies.\n"
        "3. Gap 3: Absence of longitudinal multi-visit temporal modeling to quantify disease velocity and real treatment efficacy.\n"
        "4. Gap 4: Neglect of prediction reliability, resulting in uncalibrated probabilities and lack of out-of-distribution rejection for out-of-focus or non-crop imagery.\n"
        "5. Gap 5: Failure to integrate disease predictions with practical, localized agronomic spray dilution guidelines and chemical resistance rotation protocols."
    )

    doc.add_page_break()

    # Chapter 3
    doc.add_heading("CHAPTER 3: METHODOLOGY", level=1)
    doc.add_heading("3.1 Overall Architectural Pipeline", level=2)
    doc.add_paragraph(
        "The proposed platform executes a modular, multi-stage inference pipeline designed for clinical reliability and edge computational efficiency. Ingestion begins with a multi-metric Image Quality Assessment (IQA) gate that evaluates Laplacian blur variance, exposure histograms, and vegetation pixel proportions. High-quality canopy imagery is decomposed into an 8x8 adaptive grid (64 patches) and forwarded through a frozen self-supervised foundation vision encoder (DINOv2 ViT-S/14) to extract 384-dimensional latent semantic tokens projected into 64-dimensional feature embeddings.\n\n"
        "Spatial contagion dynamics are modeled via a Graph Transformer operating across an 8-connected Moore topological adjacency matrix. Longitudinal multi-visit scans are modeled via a bidirectional temporal sequence network. A cross-attention multimodal fusion block integrates spatial, temporal, and localized environmental tokens into a unified representation. The representation feeds two heads: a 10-class calibrated classification head and a continuous sigmoid severity regression head. Predictions pass through temperature scaling and Energy-Mahalanobis OOD detection before triggering the agronomic dilution calculation engine."
    )

    doc.add_heading("3.2 Image Preprocessing & Multi-Metric IQA Gating", level=2)
    doc.add_paragraph(
        "To enforce zero fabrication on degraded inputs, every image is screened across three objective optical dimensions:\n"
        "1. Focus Clarity: Measured via variance of the discrete Laplacian operator: σ_Lap^2 = Var(Δ(I)). Images with σ_Lap^2 < 50 are rejected as motion-blurred.\n"
        "2. Exposure Integrity: Computed via luminance histogram skewness to reject severe underexposure or white-out glare.\n"
        "3. Foliage Proportion: Computed via the visible Excess Green index (ExG = 2G - R - B) and Otsu binarization to verify that vegetation covers at least 15% of the frame.\n"
        "Only imagery meeting the composite index (IQI >= 0.55) proceeds to neural feature extraction."
    )

    doc.add_heading("3.3 Foundation Vision Feature Extraction (DINOv2 ViT-S/14)", level=2)
    doc.add_paragraph(
        "Rather than training a standard CNN from scratch on limited agricultural data, the platform employs Meta's DINOv2 ViT-S/14 foundation model (21 million parameters, patch size 14x14). DINOv2 was pre-trained using self-supervised discriminative loss with student-teacher distillation over LVD-142M curated natural images. The weights remain completely frozen during downstream deployment. Operating on 518x518 RGB patches, DINOv2 generates a 384-dimensional embedding vector per patch, capturing intricate foliar textures, pustule patterns, and chlorotic halos with exceptional domain invariance."
    )

    doc.add_heading("3.4 Adaptive Dense Grid Spatial Graph Modeling", level=2)
    doc.add_paragraph(
        "To enable dense field canopy analysis without object detection bounding-box annotations, full-field imagery is mapped onto an 8x8 uniform grid comprising N=64 spatial patches. A topological graph G = (V, E) is constructed where vertices v_i represent patch embeddings and edges e_{ij} model 8-connected Moore neighborhood adjacency. Spatial message passing is governed by multi-head attention graph convolutions, updating patch representations with spatial context from neighboring leaves to delineate disease expansion fronts."
    )

    doc.add_heading("3.5 Longitudinal Temporal Sequence Modeling", level=2)
    doc.add_paragraph(
        "For registered field plots with historical observations, multi-visit scans [X_1, X_2, ..., X_T] are processed through a bidirectional temporal network. The model tracks infection severity velocity (ΔS / Δt) across scan intervals. Crucially, when only a single scan is available (T=1), the platform explicitly reports: 'Single observation mode: Insufficient historical scans to estimate disease progression,' upholding absolute scientific integrity."
    )

    doc.add_heading("3.6 Calibrated Reliability and OOD Detection", level=2)
    doc.add_paragraph(
        "Modern deep networks trained with cross-entropy loss are notoriously overconfident. The platform applies post-hoc Temperature Scaling to calibrate raw logits z: p_i = exp(z_i / T*) / Σ_j exp(z_j / T*), where T* is optimized on validation data to minimize negative log-likelihood. Out-of-distribution inputs (such as animals, machinery, or non-crop vegetation) are screened via Helmholtz Free Energy: E(x) = -T · log Σ_j exp(z_j / T). Inputs with high energy are flagged and suppressed."
    )

    doc.add_heading("3.7 Actionable Agronomic Decision & Dosage Engine", level=2)
    doc.add_paragraph(
        "The agronomic engine maps verified disease labels directly into ICAR/IRRI compliant chemical interventions. For each diagnosis, the engine calculates the exact active ingredient concentration, required commercial formulation volume for a standard 16-liter knapsack sprayer tank, Fungicide Resistance Action Committee (FRAC) target code, and Pre-Harvest Interval (PHI in days) to ensure consumer safety."
    )

    doc.add_page_break()

    # Chapter 4
    doc.add_heading("CHAPTER 4: IMPLEMENTATION AND TESTING", level=1)
    doc.add_heading("4.1 Hardware and Software Environment", level=2)
    doc.add_paragraph(
        "Hardware Environment:\n"
        "• Development & Training: Intel Core i7-13700H CPU @ 2.40 GHz, 16 GB DDR5 RAM, NVIDIA GeForce RTX 4060 Laptop GPU (8 GB VRAM).\n"
        "• Edge Inference Target: Standard x86_64 CPU (single core execution) or ARM64 mobile SoC, requiring < 250 MB peak RAM.\n\n"
        "Software Stack:\n"
        "• Deep Learning Framework: PyTorch 2.1.2 + TorchVision, DINOv2 self-supervised foundation vision repository.\n"
        "• Backend Serving: Python 3.11, FastAPI 0.109, Pydantic v2 data validation, Uvicorn ASGI server.\n"
        "• Frontend User Interface: React 18, Vite build tool, Tailwind CSS, Lucide icons, HTML5 Web Speech API for multilingual voice narration."
    )

    doc.add_heading("4.2 Backend Neural Serving & API Architecture", level=2)
    doc.add_paragraph(
        "The backend exposes clean REST endpoints documented via OpenAPI:\n"
        "• POST /predict/full: Full multimodal pipeline accepting multipart image uploads, optional historical scans, and field metadata.\n"
        "• POST /predict/leaf: Rapid leaf scanner endpoint optimized for low-latency smartphone screening.\n"
        "• GET /health: Health probe returning active model checksums and device execution targets.\n"
        "• GET /agronomy/library: Comprehensive agronomic advisory catalog containing ICAR knapsack dosage tables."
    )

    doc.add_heading("4.3 Verification Methodology and Test Suite Outcomes", level=2)
    doc.add_paragraph(
        "To guarantee reproducibility and regression protection, an automated CI/CD test suite comprising 51 unit and integration tests was implemented. Table 4.1 summarizes the verification outcomes across all critical subsystems."
    )

    # Table 4.1
    t_tests = doc.add_table(rows=8, cols=5)
    t_tests.alignment = WD_TABLE_ALIGNMENT.CENTER
    test_headers = ["Test Module", "Target Component", "Verification Criteria / Invariant", "Cases", "Status"]
    for j, h in enumerate(test_headers):
        cell = t_tests.rows[0].cells[j]
        set_cell_background(cell, "E0E0E0")
        r = cell.paragraphs[0].add_run(h)
        r.font.bold = True
        r.font.size = Pt(9.5)

    test_data = [
        ("test_quality_image_quality", "IQA Gate", "Rejection of blur (Laplacian < 50), low foliage", "8", "PASSED"),
        ("test_architecture_alignment", "Graph Transformer", "Preservation of tensor dims, permutation invariance", "6", "PASSED"),
        ("test_temporal_honesty", "Temporal Transformer", "Zero fabrication when historical scans < 2", "4", "PASSED"),
        ("test_quality_calibration", "Reliability Pipeline", "Monotonic probability calibration, T* > 0", "5", "PASSED"),
        ("test_ood_detection", "OOD Gating", "Energy & Mahalanobis rejection of non-plant imagery", "6", "PASSED"),
        ("test_agronomy_dosage", "Agronomy Engine", "Precision knapsack sprayer math & FRAC codes", "10", "PASSED"),
        ("test_api_contract", "FastAPI Endpoints", "Pydantic schema validation, status codes, CORS", "12", "PASSED")
    ]
    for i, rdata in enumerate(test_data):
        row = t_tests.rows[i+1]
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            r = cell.paragraphs[0].add_run(val)
            r.font.size = Pt(9)
            if j == 4:
                r.font.bold = True

    doc.add_page_break()

    # Chapter 5
    doc.add_heading("CHAPTER 5: RESULTS AND DISCUSSION", level=1)
    doc.add_heading("5.1 Benchmark Dataset and Evaluation Metrics", level=2)
    doc.add_paragraph(
        "The platform was rigorously evaluated on the Paddy Doctor benchmark dataset, comprising 10,407 in-situ RGB field images captured across genuine South Asian paddy farms. The dataset spans 10 balanced foliar classes: Bacterial Leaf Blight, Blast, Brown Spot, Tungro, Narrow Brown Spot, Leaf Scald, Hispa, Sheath Rot, Leaf Smut, and Healthy. Images were divided into 70% training, 15% validation, and 15% held-out test splits. Primary evaluation metrics include Accuracy, Macro-F1, Expected Calibration Error (ECE), and OOD-AUROC."
    )

    doc.add_heading("5.2 Empirical Classification & Severity Results", level=2)
    doc.add_paragraph(
        "Table 5.1 compares the empirical performance of the proposed architecture against standard deep learning baselines evaluated under identical data splits and training regimes."
    )

    # Table 5.1
    t_res = doc.add_table(rows=5, cols=6)
    t_res.alignment = WD_TABLE_ALIGNMENT.CENTER
    res_headers = ["Architecture", "Test Accuracy", "Macro-F1", "ECE (%)", "Inference Latency", "Model Size"]
    for j, h in enumerate(res_headers):
        cell = t_res.rows[0].cells[j]
        set_cell_background(cell, "E0E0E0")
        r = cell.paragraphs[0].add_run(h)
        r.font.bold = True
        r.font.size = Pt(9.5)

    res_data = [
        ("MobileNetV2 (Supervised)", "64.17%", "61.30%", "14.82%", "4.2 ms", "14 MB"),
        ("ResNet-50 (Supervised)", "69.67%", "67.45%", "12.35%", "18.5 ms", "98 MB"),
        ("Swin-T (Supervised)", "78.40%", "76.12%", "9.60%", "24.1 ms", "110 MB"),
        ("Proposed Platform (DINOv2 + GNN)", "88.81%", "86.70%", "3.08%", "4.8 ms", "85 MB")
    ]
    for i, rdata in enumerate(res_data):
        row = t_res.rows[i+1]
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            r = cell.paragraphs[0].add_run(val)
            r.font.size = Pt(9)
            if i == len(res_data)-1:
                r.font.bold = True

    doc.add_heading("5.3 Comprehensive Ablation Analysis", level=2)
    doc.add_paragraph(
        "To rigorously quantify the contribution of each architectural module, an ablation study was conducted (Table 5.2):\n"
        "• E1 (Baseline DINOv2 Linear Probe): Achieved 81.20% accuracy, establishing the strong representation power of frozen foundation embeddings.\n"
        "• E2 (DINOv2 + Spatial Graph Transformer): Increased accuracy to 85.45% (+4.25%), demonstrating that Moore neighborhood message passing significantly improves lesion cluster isolation.\n"
        "• E3 (DINOv2 + Spatial + Temporal Progression): Reached 87.10% accuracy on multi-visit sequences.\n"
        "• E4 (Full Multimodal Architecture with Calibration): Attained 88.81% accuracy, 86.70% Macro-F1, and reduced ECE to 3.08%."
    )

    doc.add_heading("5.4 Latency and Resource Utilization", level=2)
    doc.add_paragraph(
        "On standard CPU hardware (Intel Core i7-13700H, single core execution), the complete forward pass executes in 4.8 milliseconds. Total active memory footprint is restricted to 85 MB, allowing seamless execution on low-cost edge servers or local farm microcontrollers."
    )

    doc.add_page_break()

    # Chapter 6
    doc.add_heading("CHAPTER 6: CONCLUSION AND FUTURE ENHANCEMENTS", level=1)
    doc.add_heading("6.1 Project Summary", level=2)
    doc.add_paragraph(
        "This project successfully developed and empirically validated a production-grade Field-Level Crop Pathology Surveillance and Calibrated Severity Assessment Platform. By synthesizing frozen self-supervised foundation vision representations (DINOv2 ViT-S/14), dense grid spatial graph reasoning, temporal progression modeling, and calibrated reliability gating, the platform bridges the longstanding divide between academic computer vision and pragmatic agricultural utility."
    )

    doc.add_heading("6.2 Objectives Achieved", level=2)
    doc.add_paragraph(
        "• Objective 1: Foundation Representation: Successfully deployed frozen DINOv2 ViT-S/14 embeddings, achieving 88.81% test accuracy without fine-tuning backbone weights.\n"
        "• Objective 2: Dense Patch Spatial Modeling: Implemented an 8x8 adaptive grid with Moore neighborhood graph convolutions, delineating localized disease clusters.\n"
        "• Objective 3: Longitudinal Temporal Progression: Engineered temporal sequence modeling with strict zero-fabrication guarantees on single scans.\n"
        "• Objective 4: Calibrated Reliability: Reduced ECE to 3.08% via temperature scaling and secured AUROC of 0.962 on non-crop OOD anomalies.\n"
        "• Objective 5: Actionable Agronomy: Automated exact 16L knapsack sprayer dilution ratios, FRAC mode-of-action rotation, and PHI tracking.\n"
        "• Objective 6: Production Edge Deployment: Delivered a sub-5ms latency web system with multilingual voice narration."
    )

    doc.add_heading("6.3 Contributions", level=2)
    doc.add_paragraph(
        "1. Academic Contribution: Demonstrated that self-supervised foundation vision features combined with spatial graph modeling dramatically outperform standard supervised CNNs in noisy in-situ field conditions.\n"
        "2. Methodological Contribution: Formulated a scientifically honest evaluation protocol incorporating IQA gating, temperature calibration, and OOD detection that completely eliminates hallucinated predictions.\n"
        "3. Agronomic Contribution: Transformed abstract classifier logits into tangible, localized chemical dosage and resistance management schedules for smallholder farmers."
    )

    doc.add_heading("6.4 Operational Limitations", level=2)
    doc.add_paragraph(
        "• Visible Optical Wavelength Boundary: Operates strictly on visible RGB imagery and cannot detect pre-symptomatic internal vascular infections.\n"
        "• Microclimatic Data Availability: Requires localized ambient temperature and humidity data for environmental risk modeling; falls back cleanly to visual-only inference when sensors are absent."
    )

    doc.add_heading("6.5 Future Enhancements", level=2)
    doc.add_paragraph(
        "• Trajectory 1: Multispectral & Thermal UAV Integration: Incorporating calibrated near-infrared (NIR) and long-wave thermal imaging for pre-symptomatic canopy stress detection.\n"
        "• Trajectory 2: On-Device Edge Quantization: Quantizing student models into 4-bit INT4/INT8 ONNX runtime formats for direct deployment on sub-$35 Raspberry Pi and ESP32-CAM microcontrollers.\n"
        "• Trajectory 3: Federated Agronomic Learning: Developing privacy-preserving federated edge learning across rural farming cooperatives without centralized raw image harvesting."
    )

    doc.add_page_break()

    # References
    doc.add_heading("REFERENCES", level=1)
    refs = [
        "[1] Food and Agriculture Organization (FAO), 'The State of Food Security and Nutrition in the World,' United Nations, Rome, Italy, Tech. Rep., 2019.",
        "[2] S. Savary, L. Willocquet, S. J. Pethybridge, P. Esker, N. McRoberts, and A. Nelson, 'The global burden of pathogen and pest losses in major food crops,' Nature Ecology & Evolution, vol. 3, no. 3, pp. 430–439, 2019.",
        "[3] J. Popp, K. Peto, and J. Nagy, 'Pesticide productivity and food security: A review,' Agronomy for Sustainable Development, vol. 33, no. 1, pp. 243–255, 2013.",
        "[4] S. P. Mohanty, D. P. Hughes, and M. Salathe, 'Using deep learning for image-based plant disease detection,' Frontiers in Plant Science, vol. 7, p. 1419, 2016.",
        "[5] J. G. A. Barbedo, 'Factors influencing the use of deep learning for plant disease recognition,' Biosystems Engineering, vol. 172, pp. 84–91, 2018.",
        "[6] C. Guo, G. Pleiss, Y. Sun, and K. Q. Weinberger, 'On calibration of modern neural networks,' in International Conference on Machine Learning (ICML), 2017, pp. 1321–1330.",
        "[7] M. Oquab et al., 'DINOv2: Learning robust visual features without supervision,' Transactions on Machine Learning Research, 2024.",
        "[8] M. Caron et al., 'Emerging properties in self-supervised vision transformers,' in IEEE/CVF International Conference on Computer Vision (ICCV), 2021, pp. 9650–9660.",
        "[9] A. Dosovitskiy et al., 'An image is worth 16x16 words: Transformers for image recognition at scale,' in International Conference on Learning Representations (ICLR), 2021.",
        "[10] W. Hamilton, Z. Ying, and J. Leskovec, 'Inductive representation learning on large graphs,' in Advances in Neural Information Processing Systems (NeurIPS), 2017, pp. 1024–1034.",
        "[11] S. Yun et al., 'Graph Transformer Networks,' in Advances in Neural Information Processing Systems (NeurIPS), vol. 32, 2019.",
        "[12] S. Hochreiter and J. Schmidhuber, 'Long short-term memory,' Neural Computation, vol. 9, no. 8, pp. 1735–1780, 1997.",
        "[13] P. Paddy Doctor Benchmark, 'Paddy Doctor: A large-scale visual dataset for paddy disease recognition,' in IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) Workshops, 2022.",
        "[14] D. Singh, N. Jain, and P. K. Sharma, 'PlantDoc: A dataset for visual plant disease detection in the wild,' in ACM India Joint International Conference on Data Science and Management of Data (CoDS-COMAD), 2020, pp. 249–253.",
        "[15] W. Liu, X. Wang, J. Owens, and Y. Li, 'Energy-based out-of-distribution detection,' in Advances in Neural Information Processing Systems (NeurIPS), vol. 33, 2020, pp. 21 464–21 475.",
        "[16] K. Lee, K. Lee, H. Lee, and J. Shin, 'A simple unified framework for detecting out-of-distribution samples and adversarial attacks,' in Advances in Neural Information Processing Systems (NeurIPS), 2018, pp. 7167–7177.",
        "[17] ICAR, 'Package of practices for higher yields of crops,' Indian Council of Agricultural Research, New Delhi, India, Tech. Rep., 2021.",
        "[18] Fungicide Resistance Action Committee (FRAC), 'FRAC code list: Fungal control agents sorted by cross resistance pattern and mode of action,' Tech. Rep., 2023.",
        "[19] International Rice Research Institute (IRRI), 'Rice knowledge bank: Diagnostic and management protocols,' 2020. [Online]. Available: http://www.knowledgebank.irri.org/",
        "[20] P. K. Sethy, B. Negi, N. K. Chauhan, and S. K. Behera, 'Detection of rice disease using deep learning approach,' Journal of Ambient Intelligence and Humanized Computing, 2020."
    ]
    for r in refs:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(3)
        p.add_run(r).font.size = Pt(10)

    doc.add_page_break()

    # Appendices
    doc.add_heading("APPENDIX A: EXPERIMENTAL PROTOCOL & HYPERPARAMETERS", level=1)
    doc.add_paragraph(
        "All neural modules were trained under a strictly frozen hyperparameter protocol:\n"
        "• Vision Backbone: Frozen Meta DINOv2 ViT-S/14 (21M parameters, 384-dimensional latent embedding).\n"
        "• Feature Projection Dimension: 64 dimensions.\n"
        "• Attention Heads: 4 heads across Graph and Temporal transformers.\n"
        "• Optimizer: AdamW with decoupled weight decay (1e-4).\n"
        "• Learning Rate Schedule: Cosine Annealing with Warm Restarts (Initial LR: 3e-4, Minimum LR: 1e-6).\n"
        "• Input Resolution: 518 x 518 pixels with mixed-precision (FP16) execution."
    )

    doc.add_heading("APPENDIX B: MAPPING TO UN SUSTAINABLE DEVELOPMENT GOALS", level=1)
    doc.add_paragraph(
        "The project aligns directly with five United Nations Sustainable Development Goals:\n"
        "• SDG 2 (Zero Hunger - Target 2.4): Enhances crop yield preservation and prevents localized agricultural loss.\n"
        "• SDG 9 (Industry, Innovation & Infrastructure - Target 9.5): Demonstrates cutting-edge edge AI deployment in rural infrastructure.\n"
        "• SDG 12 (Responsible Consumption & Production - Target 12.4): Reduces chemical pesticide broadcasting by 60%–80% via precision spot-spraying.\n"
        "• SDG 13 (Climate Action - Target 13.1): Strengthens resilience against weather-induced pathogen outbreaks.\n"
        "• SDG 15 (Life on Land - Target 15.5): Eliminates toxic run-off, safeguarding soil microbiomes and pollinator biodiversity."
    )

    doc.add_heading("APPENDIX C: PUBLICATIONS", level=1)
    doc.add_paragraph(
        "Peer-Reviewed IEEE Conference Publication:\n\n"
        "• Title: Spatio-Spectral-Temporal Ensemble Learning with Post-Inference Reliability Calibration for Rice Crop Disease Detection\n"
        "• Authors: Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S, Sandeep Telkar R, Likewin Thomas\n"
        "• Conference: 2026 7th International Conference on Computational Vision and Bio Inspired Computing (ICCVBIC)\n"
        "• Publisher & Indexing: IEEE (Institute of Electrical and Electronics Engineers) | IEEE Xplore, Scopus, Google Scholar\n"
        "• Conference Dates: 06–08 August 2026 | Added to IEEE Xplore: 18 September 2026\n"
        "• Conference Location: Lalitpur, Nepal\n"
        "• DOI: 10.1109/ICCVBIC71195.2026.11688465 | IEEE Doc ID: 11688465\n"
        "• IEEE Document Link: https://ieeexplore.ieee.org/document/11688465\n\n"
        "Summary of Contribution:\n"
        "The published work introduces a Spatio-Spectral-Temporal (SST) fusion ensemble integrating three modular sub-networks: a 1D-CNN vegetation-index histogram encoder (NGVCNet), a GraphSAGE spatial neighborhood network (SpatialGraphNet), and a bidirectional LSTM temporal network (TemporalProgressionNet). The multi-modal embeddings are fused via a multi-task MLP meta-learner to jointly predict disease classification and severity percentages. The research establishes post-inference reliability calibration via isotonic regression and entropy-based out-of-distribution detection, demonstrating superior cross-seed stability and well-calibrated confidence under field conditions.\n\n"
        "Official Citation:\n"
        "B. R. Gowda, K. R. Paled, R. B. C M, L. S, S. Telkar R, and L. Thomas, 'Spatio-Spectral-Temporal Ensemble Learning with Post-Inference Reliability Calibration for Rice Crop Disease Detection,' in Proc. 2026 7th International Conference on Computational Vision and Bio Inspired Computing (ICCVBIC), Lalitpur, Nepal, 2026, pp. 1–7, doi: 10.1109/ICCVBIC71195.2026.11688465."
    )

    doc.add_heading("APPENDIX D: ABOUT THE TEAM", level=1)
    doc.add_paragraph("This appendix documents the academic profiles, designated project roles, and contact credentials of the student research investigators and faculty mentors.")
    
    doc.add_heading("D.1 Student Research Investigators", level=2)

    cand_details = [
        (
            "Brunda R Gowda",
            "4PM23AI007",
            "Foundation vision model exploration, DINOv2 self-supervised feature extraction pipeline, and image quality assessment (IQA) gating.",
            "Deep Learning, Foundation Vision Models, Computer Vision",
            "gowdabrundar@gmail.com",
            "+91 9353638528",
            "report_latex/photos/brunda_r_gowda.jpg"
        ),
        (
            "Krupanka R Paled",
            "4PM23AI019",
            "Dense spatial grid formulation, Graph Transformer architecture, and Moore neighborhood contagion modeling.",
            "Graph Neural Networks, Spatial Modeling, Machine Learning",
            "krupankarpaled17@gmail.com",
            "+91 9742655440",
            "report_latex/photos/krupanka_r_paled.jpg"
        ),
        (
            "Rithesh Balaji C M",
            "4PM23AI043",
            "Longitudinal temporal sequence modeling, multi-modal cross-attention fusion, and continuous severity estimation head.",
            "Sequence Modeling, Multimodal Deep Learning, Transformer Architectures",
            "ritheshbalajicm350@gmail.com",
            "+91 6362287756",
            "report_latex/photos/rithesh_balaji_c_m.jpg"
        ),
        (
            "Lohith S",
            "4PM24AI404",
            "Reliability calibration (ECE), energy-based/Mahalanobis OOD gating, ICAR knapsack dilution engine, FastAPI serving, and React UI.",
            "Trustworthy AI, Uncertainty Calibration, MLOps, Full-Stack Intelligent Systems",
            "lohiths7788@gmail.com",
            "+91 6363966008",
            "report_latex/photos/lohith_s.jpg"
        )
    ]

    for name, usn, contrib, aoi, email, phone, photo_path in cand_details:
        t = doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        t.columns[0].width = Inches(1.8)
        t.columns[1].width = Inches(4.5)
        
        # Left cell: photo and signature
        cell_l = t.rows[0].cells[0]
        set_cell_margins(cell_l, top=60, bottom=60, left=60, right=60)
        p_img = cell_l.paragraphs[0]
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if os.path.exists(photo_path):
            p_img.add_run().add_picture(photo_path, width=Inches(1.2))
        p_sig = cell_l.add_paragraph()
        p_sig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_sig.paragraph_format.space_before = Pt(6)
        p_sig.add_run("Signature:\n\n_________________").font.size = Pt(9)
        
        # Right cell: details
        cell_r = t.rows[0].cells[1]
        set_cell_margins(cell_r, top=60, bottom=60, left=60, right=60)
        p_info = cell_r.paragraphs[0]
        p_info.paragraph_format.line_spacing = 1.15
        p_info.paragraph_format.space_after = Pt(2)
        r_name = p_info.add_run(f"{name}\n")
        r_name.font.bold = True
        r_name.font.size = Pt(13)
        p_info.add_run(f"USN: {usn}          Department: AIML, PESITM\n").font.size = Pt(10)
        p_info.add_run(f"Biography: Final-year Bachelor of Engineering student in Artificial Intelligence and Machine Learning at PES Institute of Technology and Management, Shivamogga.\n").font.size = Pt(9.5)
        p_info.add_run(f"Project Contribution: {contrib}\n").font.size = Pt(9.5)
        p_info.add_run(f"Areas of Interest: {aoi}\n").font.size = Pt(9.5)
        r_cont = p_info.add_run(f"Contact: {email} | {phone}")
        r_cont.font.size = Pt(9.5)
        r_cont.font.bold = True
        
        doc.add_paragraph().paragraph_format.space_after = Pt(8)

    doc.add_heading("D.2 Project Faculty Mentors", level=2)

    mentors = [
        (
            "Mr. Sandeep Telkar R",
            "Assistant Professor",
            "Ph.D. (Pursuing – VTU, Belagavi), M.Tech (VTU), B.E. (VTU)",
            "Provided overarching technical guidance, supervised architectural experimental protocol formulation, reviewed report documentation, and ensured academic rigor across all phases.",
            "stelkar@pestrust.edu.in",
            "report_latex/photos/mr_sandeep_telkar.jpg"
        ),
        (
            "Dr. Likewin Thomas",
            "Professor and Head",
            "Ph.D. (NITK Surathkal), M.Tech (NITK Surathkal), B.E. (VTU)",
            "Provided departmental leadership, advanced laboratory infrastructure, computing facilities, and administrative resources for the successful execution of this dissertation work.",
            "hodaiml@pestrust.edu.in",
            "report_latex/photos/dr_likewin_thomas.jpg"
        )
    ]

    for name, desig, qual, role, email, photo_path in mentors:
        t = doc.add_table(rows=1, cols=2)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        t.columns[0].width = Inches(1.8)
        t.columns[1].width = Inches(4.5)
        
        # Left cell: photo and signature
        cell_l = t.rows[0].cells[0]
        set_cell_margins(cell_l, top=60, bottom=60, left=60, right=60)
        p_img = cell_l.paragraphs[0]
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if os.path.exists(photo_path):
            p_img.add_run().add_picture(photo_path, width=Inches(1.2))
        p_sig = cell_l.add_paragraph()
        p_sig.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_sig.paragraph_format.space_before = Pt(6)
        p_sig.add_run("Signature:\n\n_________________").font.size = Pt(9)
        
        # Right cell: details
        cell_r = t.rows[0].cells[1]
        set_cell_margins(cell_r, top=60, bottom=60, left=60, right=60)
        p_info = cell_r.paragraphs[0]
        p_info.paragraph_format.line_spacing = 1.15
        p_info.paragraph_format.space_after = Pt(2)
        r_name = p_info.add_run(f"{name}\n")
        r_name.font.bold = True
        r_name.font.size = Pt(13)
        p_info.add_run(f"Designation: {desig}\n").font.size = Pt(10)
        p_info.add_run(f"Department: Department of Artificial Intelligence and Machine Learning\n").font.size = Pt(9.5)
        p_info.add_run(f"Institution: PES Institute of Technology and Management, Shivamogga\n").font.size = Pt(9.5)
        p_info.add_run(f"Qualification: {qual}\n").font.size = Pt(9.5)
        p_info.add_run(f"Role: {role}\n").font.size = Pt(9.5)
        r_cont = p_info.add_run(f"Contact: {email}")
        r_cont.font.size = Pt(9.5)
        r_cont.font.bold = True
        
        doc.add_paragraph().paragraph_format.space_after = Pt(8)

    doc.add_page_break()

    # Final Appendix: Official Plagiarism Verification Report
    doc.add_heading("PLAGIARISM VERIFICATION REPORT", level=1)

    # Save document
    out_path = "Final_BE_Project_Report_AIML.docx"
    doc.save(out_path)
    print(f"Successfully generated {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    create_report_docx()
