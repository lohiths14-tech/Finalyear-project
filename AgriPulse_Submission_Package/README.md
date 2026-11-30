# 🌾 Field-Level Crop Disease Intelligence Platform — Project Submission Package
**Department of Artificial Intelligence and Machine Learning**  
**PES Institute of Technology and Management (PESITM), Shivamogga**  
**Affiliated to Visvesvaraya Technological University (VTU), Belagavi**

---

## 👥 Student Research Investigators & Team Details
- **Brunda R Gowda** (USN: `4PM23AI007`)
- **Krupanka R Paled** (USN: `4PM23AI019`)
- **Rithesh Balaji C M** (USN: `4PM23AI043`)
- **Lohith S** (USN: `4PM24AI404`)

**Project Guide:** Mr. Sandeep Telkar R, Assistant Professor, Dept. of AIML, PESITM  
**Head of Department:** Dr. Likewin Thomas, Professor & HoD, Dept. of AIML, PESITM  
**Principal:** Dr. Swamy D R, PESITM, Shivamogga  

---

## 📦 Package Contents & Directory Structure

```text
Project_Submission_Package/
│
├── 01_Working_of_Objective_1_Paper/
│   ├── Objective_1_Paper.pdf         (5-page IEEE Conference Paper on Objective 1)
│   └── Objective_1_Paper.tex         (Complete LaTeX source code)
│
├── 02_Working_of_Objective_2_Paper/
│   ├── Objective_2_Paper.pdf         (4-page IEEE Conference Paper on Objective 2)
│   └── Objective_2_Paper.tex         (Complete LaTeX source code)
│
├── 03_Survey_Paper/
│   ├── Survey_Paper.pdf              (16-page Comprehensive IEEE Review Paper)
│   ├── Survey_Paper_AgriPulse.pdf    (Review Paper reference copy)
│   └── agripulse_survey_paper.tex    (Complete LaTeX source code)
│
├── 04_Complete_Result_Paper/
│   ├── Complete_Result_Paper.pdf     (7-page IEEE Conference Paper)
│   ├── Complete_Result_Paper_AgriPulse.pdf (IEEE Paper reference copy)
│   ├── agripulse_v2_ieee_paper.pdf   (IEEE format PDF)
│   ├── agripulse_v2_ieee_paper.tex   (IEEE LaTeX source code)
│   ├── agripulse_v2_springer_ccis.pdf (Springer CCIS format PDF)
│   └── agripulse_v2_springer_ccis.tex (Springer LaTeX source code)
│
├── 05_Final_BE_Project_Report_and_Poster/
│   ├── Final_BE_Project_Report_AIML.pdf (75-page B.E. Capstone Final Project Report)
│   ├── Format Research presentation.pdf (36" x 48" Research Poster PDF)
│   ├── Format Research presentation.pptx (36" x 48" Research Poster PowerPoint)
│   └── Format Research presentation_UltraHD.png (Ultra-HD 300 DPI preview)
│
└── 06_Project_Execution_and_Source_Code/
    ├── START_PROJECT.bat             (1-click launcher for backend + frontend)
    ├── START_BACKEND.bat             (1-click script to start FastAPI server)
    ├── START_FRONTEND.bat            (1-click script to start React dashboard)
    ├── RUN_AUTOMATED_TESTS.bat       (1-click script to run pytest test suites)
    ├── EXECUTION_AND_DEMO_GUIDE.md   (Complete guide for project demonstration)
    ├── backend/                      (FastAPI server, models, IQA, calibration, agronomy)
    └── frontend/                     (React, TypeScript, Tailwind, interactive charts)
```

---

## 🚀 How to Execute the Project (Step-by-Step)

### Prerequisites
1. **Python 3.10+ / 3.11** installed.
2. **Node.js 18+ & npm** installed.

### Option A: Using 1-Click Batch Scripts (Windows)
1. Double click `START_BACKEND.bat` to launch the API server on `http://localhost:8000`.
2. Double click `START_FRONTEND.bat` to launch the interactive dashboard on `http://localhost:5173`.
3. Open your browser and navigate to `http://localhost:5173`.

### Option B: Manual Command Line Execution

#### Terminal 1 — Start Backend:
```bash
cd backend
pip install -r requirements.txt  # If running in a fresh environment
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
- Interactive Swagger API Documentation: `http://localhost:8000/docs`
- Health probe: `http://localhost:8000/api/v1/health`

#### Terminal 2 — Start Frontend:
```bash
cd frontend
npm install  # If running in a fresh environment
npm run dev
```
- Dashboard URL: `http://localhost:5173`

---

## 🎯 What to Demonstrate During Presentation & Evaluation

1. **Interactive Field Map Dashboard (`/`):**
   - Upload any rice canopy photograph.
   - Observes the $8 \times 8 = 64$ patch grid with isolated disease hotspots and automated spot-spraying containment buffers.
2. **Dense Leaf Pathology Scanner:**
   - Real-time Image Quality Assessment (sharpness, exposure, Excess Green index) + dual-head prediction (disease class + severity percentage).
3. **Spectral Vegetation Analysis:**
   - Computes visible vegetation indices (ExG, VARI, GLI) and canopy vigor distribution.
4. **Longitudinal History & Temporal Progression:**
   - Disease progression velocity tracking across sequential canopy visits.
5. **Multilingual Farmer Mode with Voice Synthesis:**
   - Actionable ICAR/IRRI chemical tank calculations (16L knapsack sprayers), FRAC rotation codes, and pre-harvest intervals with audio narration in Kannada, Hindi, Telugu, and English.
