# AgriPulse Capstone Project - Updated Action Plan & Submission Roadmap

🎉 **CONGRATULATIONS!** Having your IEEE Conference Paper **already accepted** is a huge achievement! 

Here is your updated, accurate step-by-step submission plan focused on submitting your **Survey Paper** by July 27th.

---

## 📅 Target Deadlines & Real-Time Status

| Target | Deadline | Real-Time Status | Primary File / Asset |
|---|---|---|---|
| **1. IEEE Implementation Paper** | *Completed* | 🎉 **ACCEPTED!** | `agripulse_ieee_paper.tex` |
| **2. Original Survey Paper** | **27-07-2026** (5 Days) | 🟢 **Ready for Submission** | `survey/agripulse_survey_paper.tex` |
| **3. Patent Application** | **05-08-2026** (14 Days) | 🟢 **Draft Prepared** | `agripulse_patent_draft.md` |
| **4. Final Objective 1 Demo** | **05-08-2026 onwards** | 🟢 **100% Ready** | `demo_instructions.md` + Backend/Frontend |

---

## 📄 STEP 1: Survey Paper Submission (Due: July 27)

Your Survey Paper (`survey/agripulse_survey_paper.tex`) is written in Elsevier format (`elsarticle`), targeting *Computers and Electronics in Agriculture*. It reviews 82 peer-reviewed papers under a 6-category taxonomy.

### Paper Summary:
- **Title:** *Deep Learning for Crop Disease Detection: A Systematic Survey on Spatio-Spectral-Temporal Fusion, Reliability Calibration, and Precision Agriculture Intelligence*
- **Authors:** Brunda R Gowda, Krupanka R Paled, Rithesh Balaji C M, Lohith S, Sandeep Telkar R.
- **Target Journal:** Elsevier - *Computers and Electronics in Agriculture* (Scopus Indexed / Q1).

### Submission Checklist for July 27:
1. **Gather files in `survey/` folder**:
   - `agripulse_survey_paper.tex`
   - `elsarticle.cls` (if needed by journal submission portal)
2. **Review & Compile**:
   - Verify author email addresses and institutional affiliations (PESITM Shivamogga).
   - Ensure all references and figures compile without errors.
3. **Submit**:
   - Submit the TeX file and compiled PDF to your guide / HOD or directly via the Elsevier Editorial Manager portal.

---

## 💡 STEP 2: Patent Application (Due: August 5)

Your **Form-2 Patent Specification** is ready in [agripulse_patent_draft.md](file:///e:/projects/agri%20new/agripulse_patent_draft.md).

- **Inventive Title:** "Spatio-Spectral-Temporal (SST) Multimodal AI Fusion Framework with Out-of-Distribution Calibration for Precision Crop Diagnostics"
- **Patent Claims:** Covers the SST 3-stream sub-network (1D-CNN + GraphSAGE + BiLSTM) and the post-inference probability calibration & entropy OOD rejection filter.

---

## 💻 STEP 3: Objective 1 Live Demo (Due: August 5)

Your live application is 100% functional. 

### Quick Run Command:
- **Backend:** `cd backend` ➔ `..\.venv311\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000`
- **Frontend:** `cd frontend` ➔ `npm run dev`
- **Browser:** `http://localhost:5173`

---

## 📋 Handbook 17-Phase Compliance Summary

| Handbook Phase | Status in AgriPulse Project |
|---|---|
| **Phase 1: Problem & Impact** | Detailed in Section 1 of Survey & IEEE Paper |
| **Phase 2: Domain Knowledge** | Rice disease lifecycles (Blast, Brown Spot, etc.) covered |
| **Phase 3: Literature Review** | 82 Scopus papers systematically reviewed (PRISMA protocol) |
| **Phase 4 & 5: Dataset & Preprocessing** | 8-stage image pipeline (CLAHE, Retinex, NLM Denoising) |
| **Phase 6 & 7: Feature Engineering** | Spectral indices + Spatial GNN embeddings |
| **Phase 8: Model Design & Architecture** | SST Pipeline (GraphSAGE + BiLSTM + 1D-CNN) |
| **Phase 9 & 10: Evaluation & Validation** | 98.88% Accuracy, 5-seed cross validation |
| **Phase 11: Reliability & AI Ethics** | Isotonic Calibration & OOD entropy filtering |
| **Phase 12: Computational Performance** | MobileNetV2 edge benchmark on Paddy Doctor |
| **Phase 13: Deployment** | FastAPI backend + React Vite frontend |
| **Phase 14: Reproducibility** | Full code, hyperparameters, and environment logged |
| **Phase 15: Patent Readiness** | Specification drafted in `agripulse_patent_draft.md` |
| **Phase 16: TRL & Commercialization** | TRL-5 Cloud API & Edge integration design |
| **Phase 17: Future Scope** | 9 research directions outlined in Survey Paper |
