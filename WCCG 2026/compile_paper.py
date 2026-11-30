"""
compile_paper.py — WCCG 2026 Paper Compilation Script
Runs pdflatex twice to resolve all cross-references, then verifies output.
"""
import subprocess
import sys
import os
from pathlib import Path

PAPER_DIR = Path(__file__).parent.resolve()
TEX_FILE = "wccg_2026_paper.tex"
PDF_FILE = "wccg_2026_paper.pdf"
PDFLATEX = "pdflatex"


def run_pdflatex(pass_num: int) -> bool:
    """Run pdflatex and return True if successful."""
    print(f"\n{'='*60}")
    print(f"  pdflatex pass {pass_num}")
    print(f"{'='*60}")
    result = subprocess.run(
        [PDFLATEX, "-interaction=nonstopmode", "-halt-on-error", TEX_FILE],
        cwd=str(PAPER_DIR),
        capture_output=True,
        text=True,
        timeout=120,
    )
    # Print last 30 lines of output for diagnostics
    lines = result.stdout.strip().splitlines()
    for line in lines[-30:]:
        print(f"  {line}")
    if result.returncode != 0:
        print(f"\n[ERROR] pdflatex pass {pass_num} failed (exit code {result.returncode})")
        if result.stderr:
            print(result.stderr[-500:])
        return False
    return True


def verify_pdf() -> bool:
    """Verify the output PDF exists and report size."""
    pdf_path = PAPER_DIR / PDF_FILE
    if not pdf_path.exists():
        print(f"\n[ERROR] Output PDF not found: {pdf_path}")
        return False
    size_kb = pdf_path.stat().st_size / 1024
    print(f"\n[OK] Output PDF: {pdf_path}")
    print(f"     Size: {size_kb:.1f} KB")
    return True


def check_warnings() -> None:
    """Parse the .log file for common LaTeX warnings."""
    log_path = PAPER_DIR / "wccg_2026_paper.log"
    if not log_path.exists():
        return
    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
        log_content = f.read()

    warnings = []
    for line in log_content.splitlines():
        ll = line.lower()
        if "warning" in ll and ("reference" in ll or "citation" in ll or "float" in ll):
            warnings.append(line.strip())
        if "overfull" in ll or "underfull" in ll:
            warnings.append(line.strip())

    if warnings:
        print(f"\n[WARNINGS] {len(warnings)} LaTeX warnings found:")
        for w in warnings[:15]:
            print(f"  - {w}")
        if len(warnings) > 15:
            print(f"  ... and {len(warnings) - 15} more")
    else:
        print("\n[OK] No critical LaTeX warnings detected.")

    # Check for error lines
    errors = [l.strip() for l in log_content.splitlines() if l.startswith("!")]
    if errors:
        print(f"\n[ERRORS] {len(errors)} LaTeX errors found:")
        for e in errors:
            print(f"  ! {e}")
    else:
        print("[OK] 0 LaTeX errors.")


def main():
    print(f"WCCG 2026 Paper Compilation")
    print(f"Working directory: {PAPER_DIR}")
    print(f"TeX source: {TEX_FILE}")

    # Verify source exists
    if not (PAPER_DIR / TEX_FILE).exists():
        print(f"[ERROR] Source file not found: {PAPER_DIR / TEX_FILE}")
        sys.exit(1)

    # Verify ieeeconf.cls exists
    if not (PAPER_DIR / "ieeeconf.cls").exists():
        print(f"[ERROR] ieeeconf.cls not found in {PAPER_DIR}")
        sys.exit(1)

    # Verify figure files exist in parent directory
    figures = [
        "fig1_v2_architecture.png",
        "fig2_v2_training_curves.png",
        "fig3_v2_confusion_matrix.png",
        "fig4_v2_calibration.png",
        "fig5_v2_ablation.png",
        "fig7_v2_ood_detection.png",
    ]
    parent = PAPER_DIR.parent
    missing = [f for f in figures if not (parent / f).exists()]
    if missing:
        print(f"[WARNING] Missing figure files in {parent}:")
        for m in missing:
            print(f"  - {m}")

    # Pass 1: resolve structure
    if not run_pdflatex(1):
        sys.exit(1)

    # Pass 2: resolve cross-references
    if not run_pdflatex(2):
        sys.exit(1)

    # Verify output
    if not verify_pdf():
        sys.exit(1)

    # Check warnings
    check_warnings()

    print(f"\n{'='*60}")
    print(f"  Compilation COMPLETE")
    print(f"  Output: {PAPER_DIR / PDF_FILE}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
