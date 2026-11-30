"""
Generates clean initial reference preview images for dashboard figures
so that LaTeX compiles cleanly and immediately. The user can manually
replace these PNG files with actual browser screenshots at any time.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

os.makedirs('report/figures', exist_ok=True)

screens = [
    ('dashboard_field_map.png', 'Spatial Field Canopy Map (AgriPulse 2.0)\nInteractive 20x20 Grid & Gaussian Turbo Heatmap Overlay\nPlot Severity Telemetry, Spread Risk, Edge AI Metrics'),
    ('dashboard_leaf_scanner.png', 'Leaf Diagnostic Scanner (Secondary Mode)\nMicro-Level Folia Pathology & 8-Stage Image Enhancement\nCalibrated Diagnosis, Severity %, ICAR Treatment Advisory'),
    ('dashboard_overview.png', 'AgriPulse Command Overview & Deep Health Telemetry\nReal-Time Active Neural Modules, Disease Distribution\nIn-Distribution Density & Calibration Metric Cards'),
    ('dashboard_spectral.png', 'Spectral Reflectance Analysis & Feature Fingerprint\n128-Bin NGVC Curve across Normalized Intensity Spectrum\n6-Partition Latent Feature Radar (Chlorophyll, Nitrogen, Water, Biomass)'),
    ('dashboard_history.png', 'Persistence & Field Scan Audit History Log\nSQLAlchemy/SQLite Telemetry Records with Full JSON Payloads\nTemporal Timestamp, Disease Label, Confidence, Severity Index'),
    ('dashboard_farmer_mode.png', 'Farmer Mode (ರೈತ ಸೇವೆ) & Accessibility Engine\nHigh-Contrast Multilingual Interface (Kannada, Hindi, Telugu, English)\n16L Knapsack Sprayer Tank Dilution Calculator & FRAC Stewardship'),
]

for filename, title in screens:
    filepath = os.path.join('report/figures', filename)
    if not os.path.exists(filepath):
        fig, ax = plt.subplots(figsize=(10, 5.8), dpi=200)
        ax.set_facecolor('#0f172a')
        fig.patch.set_facecolor('#0f172a')
        
        # Draw nice UI placeholder frame
        rect = plt.Rectangle((0.03, 0.05), 0.94, 0.90, fill=True, color='#1e293b', ec='#38bdf8', lw=2, transform=ax.transAxes)
        ax.add_patch(rect)
        
        # Header bar
        header = plt.Rectangle((0.03, 0.82), 0.94, 0.13, fill=True, color='#334155', ec='#38bdf8', lw=1, transform=ax.transAxes)
        ax.add_patch(header)
        
        ax.text(0.06, 0.88, "🌾 AgriPulse 2.0 Enterprise Intelligence Console", color='#38bdf8', fontsize=13, weight='bold', transform=ax.transAxes)
        ax.text(0.75, 0.88, "● LIVE TELEMETRY", color='#4ade80', fontsize=11, weight='bold', transform=ax.transAxes)
        
        # Center title
        ax.text(0.5, 0.50, title, color='#f8fafc', fontsize=13, ha='center', va='center', weight='semibold', transform=ax.transAxes, linespacing=1.6)
        ax.text(0.5, 0.18, "[ Actual Web Dashboard Screenshot Surface — User Can Replace File Directly ]", color='#94a3b8', fontsize=9.5, ha='center', va='center', style='italic', transform=ax.transAxes)
        
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis('off')
        plt.tight_layout()
        plt.savefig(filepath, bbox_inches='tight', facecolor='#0f172a')
        plt.close()
        print(f"Generated {filepath}")
