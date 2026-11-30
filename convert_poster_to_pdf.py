import os
import sys
import win32com.client
from win32com.client import gencache

ppt_path = os.path.abspath("Format Research presentation.pptx")
pdf_path = os.path.abspath("Format Research presentation.pdf")
img_ultra_path = os.path.abspath("Format Research presentation_UltraHD.png")
img_preview_path = os.path.abspath("poster_preview.png")

if not os.path.exists(ppt_path):
    print(f"Error: File '{ppt_path}' does not exist.", file=sys.stderr)
    sys.exit(1)

print(f"Converting '{ppt_path}' to True HD Print PDF (Vector + Full-Res 600 DPI Images) and Ultra-HD PNGs...")

powerpoint = None
try:
    powerpoint = gencache.EnsureDispatch("PowerPoint.Application")
    try:
        deck = powerpoint.Presentations.Open(ppt_path, ReadOnly=1, Untitled=0, WithWindow=0)
    except Exception as e:
        print(f"WithWindow=0 failed ({e}), opening with Visible=True...")
        powerpoint.Visible = 1
        deck = powerpoint.Presentations.Open(ppt_path, ReadOnly=1, Untitled=0, WithWindow=1)

    # 1. Export Print-Intent PDF via valid COM PrintRange
    print("Exporting High-Quality Print PDF (Intent=ppFixedFormatIntentPrint)...")
    try:
        rng = deck.PrintOptions.Ranges.Add(1, 1)
        deck.ExportAsFixedFormat(
            pdf_path,
            2,      # ppFixedFormatTypePDF
            2,      # ppFixedFormatIntentPrint
            0,      # FrameSlides = msoFalse
            1,      # HandoutOrder
            1,      # ppPrintOutputSlides
            0,      # PrintHiddenSlides = msoFalse
            rng,    # Valid COM PrintRange object
            1,      # ppPrintAll
            "",     # SlideShowName
            True,   # IncludeDocProperties
            True,   # KeepIRMSettings
            True,   # DocStructureTags
            True,   # BitmapMissingFonts
            False,  # UseISO19005_1
        )
        print(f"Successfully exported Print-Intent PDF: '{pdf_path}'")
    except Exception as ex_pdf:
        print(f"ExportAsFixedFormat failed ({ex_pdf}), falling back to SaveAs(32)...")
        deck.SaveAs(pdf_path, 32)
        print(f"Saved PDF via SaveAs: '{pdf_path}'")

    # 2. Export Master Ultra-HD Poster Image (5400 x 7200 px)
    slide = deck.Slides(1)
    print("Exporting Ultra-HD Master Image (5400 x 7200 px)...")
    slide.Export(img_ultra_path, "PNG", 5400, 7200)

    # 3. Export High-Res Preview for quick UI checks (2700 x 3600 px)
    print("Exporting HD Preview Image (2700 x 3600 px)...")
    slide.Export(img_preview_path, "PNG", 2700, 3600)

    deck.Close()

    # 4. Upgrade downsampled PDF raster images back to full lossless 600 DPI sources via PyMuPDF
    try:
        import fitz
        # Map expected (approx_x_in, approx_y_in) bounding box top-left positions -> lossless source paths
        source_map = [
            (0.95, 0.24, "report_latex/pesitm_logo.png"),
            (32.85, 0.22, "report_latex/vtu_logo.png"),
            (12.52, 8.14, "poster_figures_hd/fig1_v2_architecture_hd.png"),
            (24.29, 8.14, "poster_figures_hd/fig5_v2_ablation_hd.png"),
            (24.92, 13.96, "poster_figures_hd/fig3_v2_confusion_matrix_hd.png"),
            (24.29, 22.97, "poster_figures_hd/fig7_v2_ood_detection_hd.png"),
            (24.27, 28.60, "poster_figures_hd/ui_field_clean.png"),
            (29.83, 28.60, "poster_figures_hd/ui_leaf_clean.png"),
            (24.27, 32.04, "poster_figures_hd/ui_farmer_clean.png"),
        ]
        doc = fitz.open(pdf_path)
        page = doc[0]
        replaced = 0
        for info in page.get_image_info(xrefs=True):
            bx, by = info["bbox"][0] / 72.0, info["bbox"][1] / 72.0
            bw, bh = (info["bbox"][2] - info["bbox"][0]) / 72.0, (info["bbox"][3] - info["bbox"][1]) / 72.0
            best = None
            best_dist = 999.0
            for sx, sy, spath in source_map:
                if not os.path.exists(spath):
                    continue
                d = abs(bx - sx) + abs(by - sy)
                if d < 0.85 and bw > 1.5 and bh > 1.5 and d < best_dist:
                    best = spath
                    best_dist = d
            if best:
                page.replace_image(info["xref"], filename=os.path.abspath(best))
                replaced += 1
        tmp_hd = pdf_path + ".hd.tmp"
        doc.save(tmp_hd, garbage=4, deflate=True)
        doc.close()
        os.replace(tmp_hd, pdf_path)
        print(f"Upgraded {replaced} embedded images in PDF to full lossless native PNG resolution.")
    except Exception as ex_hd:
        print(f"Warning: Native image upgrade skipped ({ex_hd})")

    # 5. Stamp clean AgriPulse PDF metadata and exact 150 DPI on UltraHD PNG
    try:
        from pypdf import PdfReader, PdfWriter
        reader = PdfReader(pdf_path)
        writer = PdfWriter()
        writer.append(reader)
        writer.add_metadata({
            "/Title": "AgriPulse Research Poster — Spatio-Spectral-Temporal Ensemble Learning for Rice Crop Disease Detection",
            "/Subject": "AgriPulse — Field-Level Rice Crop Disease Intelligence (PESITM AIML Exhibition 2026-27)",
            "/Author": "Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S",
            "/Keywords": "AgriPulse, Crop Disease Detection, DINOv2, GraphSAGE, ONNX, Calibration, OOD, IEEE ICCVBIC 2026",
            "/Creator": "PESITM AIML AgriPulse Poster Pipeline (36 x 48 in)",
        })
        tmp_pdf = pdf_path + ".meta.tmp"
        with open(tmp_pdf, "wb") as f_out:
            writer.write(f_out)
        os.replace(tmp_pdf, pdf_path)
        print("Updated PDF document metadata cleanly to 'AgriPulse'.")
    except Exception as ex_meta:
        print(f"Warning: Could not update PDF metadata: {ex_meta}")

    try:
        from PIL import Image
        im_u = Image.open(img_ultra_path)
        im_u.save(img_ultra_path, dpi=(150, 150))
        print("Stamped exact 150 DPI on UltraHD PNG.")
    except Exception as ex_png:
        print(f"Warning: Could not stamp PNG DPI: {ex_png}")

    print("All High-Resolution assets successfully generated!")
except Exception as ex:
    print(f"Conversion error: {ex}", file=sys.stderr)
    sys.exit(1)
finally:
    if powerpoint:
        try:
            powerpoint.Quit()
        except Exception:
            pass
