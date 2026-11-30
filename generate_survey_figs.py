"""
Generate all 5 TikZ-replacement PNG figures for the survey paper.
Run once; then the .tex replaces tikzpicture blocks with \includegraphics.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
import os

OUT = r"e:\projects\agri new\survey_figs"
os.makedirs(OUT, exist_ok=True)

NAVY  = "#002060"
DKGRN = "#006450"
GRAY  = "#888888"
DPI = 400

# ─────────────────────────────────────────────────────────────
# FIG 1: Timeline
# ─────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(13, 3.2))
ax.set_xlim(-0.5, 14); ax.set_ylim(-1.2, 3.0); ax.axis("off")

xs   = [0, 1.5, 3, 4.5, 6, 7.5, 9, 10.5, 12, 13]
yrs  = ["2012","2014","2016","2018","2019","2020","2021","2022","2024","2026"]
evts = ["AlexNet\n(Krizhevsky)","","PlantVillage\nCNN (Mohanty)","GraphSAGE\n(Hamilton)",
        "MobileNetV2\nfor Agriculture","CNN-RNN Fusion\n(Khaki)","Ensemble\nMethods",
        "ViT /\nFoundation Models","Multimodal+\nCalibration","Reliability-Aware\nMultimodal Systems"]
alts = [False, None, False, True, False, True, False, True, False, True]  # None = no label

ax.annotate("", xy=(13.8,0), xytext=(-0.3,0),
            arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=5.625))

for x, yr, evt, alt in zip(xs, yrs, evts, alts):
    ax.plot([x,x],[-0.12,0.12], color=GRAY, lw=2.8125)
    ax.text(x,-0.25, yr, ha="center", va="top", fontsize=13)
    if alt is None: continue
    y = 1.5 if alt else 0.8
    box = FancyBboxPatch((x-1.25, y), 2.5, 0.55,
                         boxstyle="round,pad=0.05",
                         linewidth=1, edgecolor=NAVY, facecolor="#d0d8f0")
    ax.add_patch(box)
    ax.text(x, y+0.275, evt, ha="center", va="center", fontsize=12, color="#000040")
    ax.annotate("", xy=(x,0.12), xytext=(x, y),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=2.25))

# era braces
for (x0,x1,col,lbl) in [(0,2.9,"#aabbff","Pre-deep-learning"),
                          (3,7.4,"#ffcc88","CNN Era"),
                          (7.5,13.2,"#88ddbb","Multimodal AI Era")]:
    ax.annotate("", xy=(x1,-0.6), xytext=(x0,-0.6),
                arrowprops=dict(arrowstyle="-", color=col, lw=8.4375))
    ax.text((x0+x1)/2,-0.82, lbl, ha="center", fontsize=12.5, style="italic", color="#444")

ax.text(13.9, 0, "Year", fontsize=14.5, va="center", color=NAVY, fontweight="bold")
plt.tight_layout(pad=0.3)
fig.savefig(os.path.join(OUT,"fig_timeline.png"), dpi=DPI, bbox_inches="tight")
plt.close(); print("fig_timeline.png done")

# ─────────────────────────────────────────────────────────────
# FIG 2: PRISMA flow diagram
# ─────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(5.5, 7))
ax.set_xlim(0,6); ax.set_ylim(0,8); ax.axis("off")

boxes = [
    (3, 7.2, "Initial Database Search:\n6,740 records identified"),
    (3, 5.7, "After Duplicate Removal:\n4,812 records"),
    (3, 4.2, "Title & Abstract Screening:\n621 records retained"),
    (3, 2.7, "Full-Text Eligibility Assessment:\n148 records assessed"),
    (3, 1.2, "Studies Included in Survey:\n82 studies"),
]
notes = [
    "−1,928 duplicates removed",
    "−4,191 irrelevant titles/abstracts",
    "−473 excluded after screening",
    "−66 excluded (no quant. results)",
]

for (cx, cy, lbl) in boxes:
    box = FancyBboxPatch((cx-2, cy-0.5), 4, 0.9,
                         boxstyle="round,pad=0.1",
                         linewidth=1.2, edgecolor=NAVY, facecolor="#e8f0ff")
    ax.add_patch(box)
    ax.text(cx, cy, lbl, ha="center", va="center", fontsize=14.5, fontweight="bold")

for i, ((_, cy1, _), (_, cy2, _), note) in enumerate(zip(boxes[:-1], boxes[1:], notes)):
    ax.annotate("", xy=(3, cy2+0.5), xytext=(3, cy1-0.5),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=4.21875))
    ax.text(3.15, (cy1-0.5+cy2+0.5)/2, note, va="center", fontsize=13, color="#555")

plt.tight_layout(pad=0.3)
fig.savefig(os.path.join(OUT,"fig_prisma.png"), dpi=DPI, bbox_inches="tight")
plt.close(); print("fig_prisma.png done")

# ─────────────────────────────────────────────────────────────
# FIG 3: Taxonomy tree
# ─────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 6.5))
ax.set_xlim(-1, 15); ax.set_ylim(-5.5, 1.5); ax.axis("off")

def bbox(ax, cx, cy, w, h, text, fc="#e8f0ff", ec=NAVY, fs=8, bold=False):
    b = FancyBboxPatch((cx-w/2, cy-h/2), w, h,
                       boxstyle="round,pad=0.1", lw=3.375, edgecolor=ec, facecolor=fc)
    ax.add_patch(b)
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal")

def line(ax, x1,y1,x2,y2):
    ax.annotate("", xy=(x2,y2), xytext=(x1,y1),
                arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=3.09375))

# Root
bbox(ax,7,0.8,14,0.7,"AI-Based Crop Disease Detection Methods", fc="#d0d8f0", fs=10, bold=True)

cats = [
    (1.2,  -0.8, "Cat I:\nSingle-Image CNNs",     ["AlexNet/VGGNet","ResNet/MobileNet","ViT/EfficientNet"]),
    (4.0,  -0.8, "Cat II:\nTransfer & Domain",     ["Fine-tuned ImageNet","Adversarial Adapt.","MMD Regularisation"]),
    (6.8,  -0.8, "Cat III:\nGNN Spatial Models",   ["GCN Spatial","GraphSAGE Inductive","GAT Attention"]),
    (9.6,  -0.8, "Cat IV:\nRecurrent/Temporal",    ["LSTM/BiLSTM","ConvLSTM Spatio-Temp.","Transformer Seq."]),
    (12.4, -0.8, "Cat V:\nMultimodal Ensembles",   ["Dual-Stream RGB+NIR","Soft Voting Ensembles","Reliability-Aware"]),
]
# Cat VI spans bottom
cat6 = (7.0, -0.8, "Cat VI:\nReliability-Aware",  ["Temperature Scaling","OOD Detection","End-to-End Reliability"])

for (cx, cy, lbl, subs) in cats:
    bbox(ax, cx, cy, 2.5, 0.75, lbl, fc="#dcf0dc", ec=DKGRN, fs=7.5)
    ax.plot([7, cx], [0.45, cy+0.375], color=GRAY, lw=2.25)
    for k, s in enumerate(subs):
        sy = cy - 1.1 - k*0.65
        bbox(ax, cx, sy, 2.3, 0.52, s, fc="#f5f5f5", ec="#aaa", fs=6.5)
        ax.plot([cx, cx], [cy-0.375, sy+0.26], color="#bbb", lw=1.96875)

# Cat VI at bottom centre spanning full width
bbox(ax, 7.0, -4.6, 13.5, 0.75, "Cat VI: Reliability-Aware (Full SST + Calibration + OOD + EMA)", fc="#dcf0dc", ec=DKGRN, fs=8, bold=True)

plt.tight_layout(pad=0.3)
fig.savefig(os.path.join(OUT,"fig_taxonomy.png"), dpi=DPI, bbox_inches="tight")
plt.close(); print("fig_taxonomy.png done")

# ─────────────────────────────────────────────────────────────
# FIG 4: Metrics heatmap
# ─────────────────────────────────────────────────────────────
data = np.array([
    [1,0,0,1,0,0,0],
    [1,1,0,1,0,0,0],
    [1,0,1,1,1,0,0],
    [1,0,0,1,0,0,0],
    [1,1,1,1,1,1,0],
    [1,1,1,1,1,1,1],
], dtype=float)

fig, ax = plt.subplots(figsize=(7, 4))
cax = ax.imshow(data, cmap="YlGn", vmin=0, vmax=1, aspect="auto")
ax.set_xticks(range(7))
ax.set_xticklabels(["Accuracy","Precision","Recall","F1-Score","AUC","Sev. MAE","ECE"],
                   rotation=35, ha="right", fontsize=14.5)
ax.set_yticks(range(6))
ax.set_yticklabels([f"Cat. {i}" for i in ["I","II","III","IV","V","VI"]], fontsize=15.5)
cbar = fig.colorbar(cax, ax=ax, ticks=[0,1])
cbar.ax.set_yticklabels(["Not Reported","Reported"], fontsize=13.5)
ax.set_title("Evaluation Metrics Reported by Taxonomy Category", fontsize=15.5, pad=8)
plt.tight_layout()
fig.savefig(os.path.join(OUT,"fig_metrics_heatmap.png"), dpi=DPI, bbox_inches="tight")
plt.close(); print("fig_metrics_heatmap.png done")

# ─────────────────────────────────────────────────────────────
# FIG 5: Gap coverage bar chart
# ─────────────────────────────────────────────────────────────
gaps      = ["Gap 1\n(Benchmark)","Gap 2\n(Calibration)","Gap 3\n(Spatial)",
             "Gap 4\n(Edge)","Gap 5\n(Temporal)","Gap 6\n(Reliability)"]
single    = [1,0,0,2,0,0]
transfer  = [2,0,0,3,2,0]
sst       = [3,5,5,4,4,5]

x = np.arange(len(gaps)); w = 0.25
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(x - w,   single,   w, label="Single CNN",   color="#6688cc", edgecolor="#335")
ax.bar(x,       transfer, w, label="Transfer Learning", color="#ee9944", edgecolor="#a60")
ax.bar(x + w,   sst,      w, label="Reliability-Aware Multimodal System", color="#44aa77", edgecolor="#006")
ax.set_xticks(x); ax.set_xticklabels(gaps, fontsize=15)
ax.set_ylabel("Coverage Score (0–5)", fontsize=15.5)
ax.set_ylim(0, 6)
ax.legend(fontsize=14.5); ax.grid(axis="y", color="#ddd", lw=1.96875)
ax.set_title("Research Gap Coverage Across Key Method Categories", fontsize=16.5, pad=8)
plt.tight_layout()
fig.savefig(os.path.join(OUT,"fig_gap_radar.png"), dpi=DPI, bbox_inches="tight")
plt.close(); print("fig_gap_radar.png done")

print("\nAll figures saved to:", OUT)



