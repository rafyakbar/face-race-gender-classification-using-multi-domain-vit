# AGENTS.md

Agent-focused guide for **face-race-gender-classification-using-multi-domain-vit**.

## Project Overview

This repository houses **two independent research tracks** for facial race and gender classification on the **DemogPairs** dataset (`10,800` images, `600` unique subjects, `6` intersectional classes: `3 Races × 2 Genders`, `1,800` images/class) using frozen **Vision Transformer (ViT-Base)** `[CLS]` embeddings (`768-D` per backbone):

| Track | Feature Set | Evaluation Protocol | Headline Result | Primary Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| `2_fitur/` | Dual-domain (`ViT-Emotion` + `ViT-Age`, `1,536-D`) + SVM | Image-level stratified 80:20 split (`8,640`/`2,160`, `random_state=42`) | **92.08%** test accuracy (`1,989/2,160`, CV mean `90.17%`) | JEEEMI 2027 manuscripts (EN/ID), BIMA 2026 report/poster/proposal, Logbook (`SS-01`–`SS-10`), Video Profil docs |
| `3_fitur/` | Tri-domain (`ViT-Face` + `ViT-Emotion` + `ViT-Age`, `2,304-D`) + 4 classifier families | **Primary:** Subject-disjoint 80:20 split (`480`/`120` subjects, 0% leakage)<br>**Archived:** Subject-overlap baseline | **88.66%** LR Tri / **88.61%** SVM Tri (subject-disjoint)<br>Archived overlap: **93.70%** SVM Tri | IEEE Access resubmission (`Access-2026-50857`), 34 active notebooks, LaTeX EN/ID packages, review dossiers |

**Critical rule:** Never mix metrics across tracks or splits. Always specify whether a number is from `2_fitur/` (dual-domain, image-level split), `3_fitur/` primary (subject-disjoint), or `3_fitur/` archived (`experiment/code/archive/`, subject-overlap).

### ViT Backbones (Hugging Face)
- `ViT-Face`: `skutaada/VIT-VGGFace` (`768-D`)
- `ViT-Emotion`: `dima806/facial_emotions_image_detection` (`768-D`)
- `ViT-Age`: `dima806/facial_age_image_detection` (`768-D`)

## Repository Structure

```text
face-race-gender-classification-using-multi-domain-vit/
├── AGENTS.md                        # Agent instructions (this file)
├── README.md                        # Human-facing repo index
├── .gitignore                       # Ignores *.pkl, datasets, models/, features/, *.7z/*.zip, resubmission_upload/
├── .agents/skills/                  # Local academic skills: ar-paper-reviewer, ar-paper-revision, ar-paper-revision-coach
├── 2_fitur/
│   ├── README.md                    # Track metrics, JEEEMI formatting status, authors
│   ├── biografi.md                  # 5-author Indonesian biographies for JEEEMI
│   ├── prompts.txt                  # Chronological prompt & audit log
│   ├── images/                      # 5 author portrait photos (author_*.jpg)
│   ├── manuskrip/                   # jeeemi/ (Draft ID - JEEEMI v1.0–v1.3, Draft ID/EN v1.x, template-JEEEMI2027.docx,
│   │                                #   aturan.txt, aturan_penulisan_jeeemi.txt, Proposed Method v1.2.*, referensi/, backup/) & jrc/
│   ├── luaran_bima/                 # BIMA 2026 progress report, poster PPTX, PDP/PPS proposal
│   ├── logbook/
│   │   ├── generate_logbook.py      # Builds Logbook Rezky 2 Fitur.xlsx
│   │   ├── generate_logbook_docx_pdf.py  # Builds Logbook .docx + SS-*.docx/pdf (Word COM)
│   │   ├── Logbook Rezky 2 Fitur.{docx,xlsx}
│   │   ├── scripts/                 # SS-02..SS-07, SS-09, SS-10 (*.py; no SS-01/SS-08 scripts)
│   │   ├── ss/                      # Cached clf_demogpairs_svm_vit-emotion-age_SVC.pkl (gitignored; SS-09 expects logbook/model/)
│   │   └── lampiran/                # 39 evidence files (DOC-01..02, SS-01..SS-10 .{png,docx,pdf}, SS-10_Percobaan_*)
│   ├── video_profil/                # Official rules & guides only (videos/scripts not stored here)
│   ├── sessions/                    # Track session logs (session_2026-12-13*.md)
│   ├── chat/                        # Internal communication (chat.txt, sslogbook.jpeg)
│   ├── backup/                      # Secondary backup of Draft ID - JEEEMI v1.0.docx
│   ├── paper/                       # Empty placeholder directory
│   └── archive/                     # template/ (official BIMA/poster templates & legacy 3-feature report)
└── 3_fitur/                         # DO NOT restructure without full cross-reference audit
    ├── README.md, WORKFLOW.md
    ├── paper_outline_v1.0.md        # Archived pre-revision (subject-overlap)
    ├── paper_outline_v1.1.md        # Active IEEE Access revision (subject-disjoint)
    ├── experiment/
    │   ├── 00_overview.md .. 05_results.md, dataset_demogpairs.md
    │   └── code/
    │       ├── app.py               # Gradio demo (currently wired to dual-domain emotion+face)
    │       ├── 1.1_vit-{age,emotion,face}_demogpairs.ipynb
    │       ├── 2.{1,2,4,5}.{1..7}_*.ipynb   # SVM (2.1), GNB (2.2), RF (2.4), LR (2.5) — no 2.3
    │       ├── 3.{0,1,2}_*.ipynb            # compare, statistical_significance, memory_consumption
    │       ├── utils/               # constants, dataset, extraction, evaluation, serialization, display, time_helpers
    │       ├── scripts/             # auto_run_experiments.py, run_gnb_queue.py, run_remaining_queue.py, *.bat
    │       ├── results/             # 28 JSON + 3 execution logs
    │       ├── md/, images/, times/ # Generated markdown summaries, confusion matrices, extraction timings
    │       ├── dataset/             # Metadata .txt only (demogpairs/images/ NOT present on disk)
    │       └── archive/             # Pre-revision models_old/ (28 .pkl, gitignored), notebook_old/, results_old/, md_old/
    ├── paper_v1/, paper_v2/         # Modular Markdown manuscripts (paper_v2/ is active, 51 refs)
    ├── paper_latex_en/, paper_latex_id/           # v1.0 LaTeX
    ├── paper_latex_en_v2/, paper_latex_id_v2/     # Active v2.0 LaTeX (ieeeaccess.cls)
    ├── paper_latex_en_v2_literal/                 # Literal EN re-translation variant
    ├── paper_reviews/, paper_reviews_ieee/        # Mock reviews & official IEEE Access R&R dossier
    ├── paper_submission/, references/, related_works/, rules/, docs/, template/
    ├── paper_ai_detection/, images/, sessions/    # 16 session logs (2026-09-06..2026-11-23)
    ├── resubmission_upload/         # Gitignored (62.2 MB)
    └── resubmission_upload.7z       # Gitignored (45.35 MB)
```

## Environment & Toolchain

There is **no** `requirements.txt`, `pyproject.toml`, `environment.yml`, or `Makefile` in this repository.

- **Local verified CLI tools:**
  - `python` (Python 3.14.6 via FlyEnv) and `pip`
  - `git`
  - MiKTeX: `pdflatex`, `xelatex`, `latexmk`, `bibtex`, `biber`, `pdftoppm`
  - LibreOffice (`soffice`): **not installed / not in PATH** (PDF conversion in `2_fitur/logbook/` uses Microsoft Word COM via PowerShell)
- **ML / Experiment environment (`3_fitur/`):** Documented conda environment `torch-gpu` (Python 3.11; PyTorch 2.10+cu126, Transformers 5.7.0, scikit-learn 1.8.0, imbalanced-learn, joblib, pandas, numpy, pillow, matplotlib, seaborn, tqdm, gradio, nbconvert).
- **`2_fitur/logbook/` packages:**
  - Generators & `SS-02`..`SS-07`: `Pillow`, `openpyxl`, `python-docx`.
  - `SS-09` & `SS-10`: `gradio`, `joblib`, `numpy`, `pandas`, `torch`, `playwright`, `scikit-learn`, `transformers` (requires a dedicated venv/conda env with those packages installed).

## Actionable Commands & Workflows

### 1. Syntax-check `2_fitur/logbook/` Python files (PowerShell)
PowerShell does not expand globs for Python, so collect file paths explicitly:
```powershell
$files = Get-ChildItem "2_fitur/logbook/*.py","2_fitur/logbook/scripts/*.py" | Select-Object -ExpandProperty FullName
python -m py_compile $files
```

### 2. Rebuild `2_fitur/` logbook outputs
Run directly (not via `python -m` from repo root, because `generate_logbook_docx_pdf.py` imports `from generate_logbook import ...`):
```powershell
python 2_fitur/logbook/generate_logbook.py
python 2_fitur/logbook/generate_logbook_docx_pdf.py   # Requires Microsoft Word COM on Windows
```

### 3. Run `2_fitur/` evidence & Gradio demo scripts
```powershell
python 2_fitur/logbook/scripts/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py --serve   # Interactive Gradio UI
python 2_fitur/logbook/scripts/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py           # Capture screenshot to lampiran/
python 2_fitur/logbook/scripts/SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.py         # Run 6 held-out trials -> lampiran/
```
Note: `SS-02`, `SS-03`, `SS-09`, and `SS-10` depend on external dataset/feature paths (`D:\Rafy\Research\Face Race Gender v4`) and Chrome (`C:\Program Files\Google\Chrome\Application\chrome.exe`).

### 4. Compile IEEE Access LaTeX manuscripts (`3_fitur/`)
```powershell
Push-Location "3_fitur/paper_latex_en_v2"
pdflatex -interaction=nonstopmode access.tex
bibtex access
pdflatex -interaction=nonstopmode access.tex
pdflatex -interaction=nonstopmode access.tex
Pop-Location
```
Same sequence applies to `paper_latex_id_v2/` and `paper_latex_en_v2_literal/`. LaTeX auxiliary files (`*.aux`, `*.log`, `*.bbl`, `*.blg`, `*.out`, etc.) are gitignored; `.tex`, `.bib`, `.cls`, `.bst`, `.sty`, and `.pdf` are tracked.

### 5. Run `3_fitur/` experiment notebooks
Notebook execution queue scripts live in `3_fitur/experiment/code/scripts/` (`auto_run_experiments.py`, `run_gnb_queue.py`, `run_remaining_queue.py`, plus `.bat` wrappers). They skip notebooks whose output JSON already contains `"test_accuracy"`. Before running extraction, training, or `3_fitur/experiment/code/app.py`, note that `experiment/code/dataset/demogpairs/images/`, `experiment/code/features/`, and `experiment/code/models/` are **currently absent on disk** (gitignored/regenerable).

### 6. Local academic review & revision skills (`.agents/skills/`)
- `ar-paper-reviewer`: Mock peer review & Round 2+ re-review verification (`scripts/ars_peer_reviewer.py`).
- `ar-paper-revision`: Block-anchored revision patches & Response to Reviewers (`scripts/ars_apply_revision_patch.py`).
- `ar-paper-revision-coach`: Deconstruct reviewer comments & build revision roadmap (`scripts/ars_revision_coach.py`).

## Verified Benchmark Reference

### `2_fitur/` — Dual-Domain, Image-Level Stratified 80:20 (`N = 2,160`)
| Model | Dim | Accuracy | Precision | Recall | F1 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Age + SVM` | 768-D | 87.64% | 87.67% | 87.64% | 87.65% |
| `MD-ViT` (Putri et al., 2025 baseline) | 1,536-D | 89.07% | 89.09% | 89.07% | 89.06% |
| `Emotion + SVM` | 768-D | 90.19% | 90.20% | 90.19% | 90.17% |
| **Proposed (`Emotion + Age` + SVM)** | **1,536-D** | **92.08%** | **92.10%** | **92.08%** | **92.09%** |

Best config: `SVC(kernel="rbf", C=10, gamma="scale", degree=2, tol=0.001, probability=True)`. 5-fold CV mean: `90.17%` (`[90.97, 90.62, 89.41, 90.22, 89.64]`).

### `3_fitur/` — Tri-Domain, Subject-Disjoint 80:20 vs Archived Overlap (`N = 2,160`)
| Classifier (Best Config) | Subject-Disjoint (Primary) | Subject-Overlap (Archived) | Drop |
| :--- | :--- | :--- | :--- |
| **LR Tri-Domain** (`MinMaxScaler` + `PCA` inside CV) | **88.66%** (Macro F1 `0.8868`, Wilson CI `[87.25%, 89.93%]`) | 92.73% | `-4.07 pp` |
| **SVM Tri-Domain** | **88.61%** (Macro F1 `0.8863`, Wilson CI `[87.20%, 89.88%]`) | **93.70%** | `-5.09 pp` |
| RF Tri-Domain / Dual | 85.00% | 86.85% | — |
| GNB Dual (`Emotion⊕Face`) / Tri | 84.31% (Tri: 83.61%) | 85.05% | — |

Fairness gap (EOD = Max − Min Recall) for both LR and SVM Tri (subject-disjoint): `9.72 pp` (`White_Males` 94.44% vs `Black_Females` 84.72%).

## Gotchas & Known Discrepancies

1. **Cross-track cell/line coupling (`2_fitur/` → `3_fitur/`):** `SS-04`..`SS-07` read exact lines (`extraction.py` lines 53–77) and exact notebook cell indices (`cells[3]`, `cells[5]`, `cells[8]`, `cells[9]`) inside `3_fitur/experiment/code/`. Do not reorder those cells or lines without updating `2_fitur/logbook/scripts/`.
2. **Wrong HF model names in `generate_logbook_docx_pdf.py`:** `SS_EXPLANATIONS["SS-05_..."]` (~line 45) still says `trpakov/vit-face-expression` and `nateraw/vit-age-classifier`; the actual models used by `README.md`, `SS-05`, and `SS-09` are `dima806/facial_emotions_image_detection` and `dima806/facial_age_image_detection`.
3. **Model cache path mismatch in `2_fitur/logbook/`:** `SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py` line 22 points to `logbook/model/clf_demogpairs_svm_vit-emotion-age_SVC.pkl`, but on disk the `.pkl` currently sits in `logbook/ss/` (`logbook/model/` does not exist). (Previously noted `Draft EN - JEEEMI v1.0/v2.0.docx` are no longer present; active formatted draft is `Draft ID - JEEEMI ... v1.3.docx`.)
4. **Hardcoded Windows paths:**
   - `2_fitur/logbook/scripts/SS-02,03,09,10` hardcode `D:\Rafy\Research\Face Race Gender v4`, `C:\Windows\Fonts\*.ttf`, and `C:\Program Files\Google\Chrome\Application\chrome.exe`.
   - `3_fitur/experiment/code/scripts/*.py` and `*.bat` hardcode `C:\Users\Rafy\miniconda3\envs\torch-gpu\python.exe` (Python scripts fall back to `sys.executable`).
5. **Import side effect in `3_fitur/experiment/code/utils/__init__.py`:** Importing `utils` suppresses all Python warnings globally and calls `optimize_cpu_affinity(p_core_threads=12)` on `win32` (assumes Intel i9-13900H P-cores).
6. **`3_fitur/experiment/code/app.py`:** Currently loads dual-domain `clf_demogpairs_svm_vit-emotion-face_SVC.pkl` (tri-domain lines are commented out) and requires `models/` to be restored locally.
7. **`3_fitur/` doc discrepancy:** `README.md` reports `912` parameter combos / `31,920` CV fits and `0.0046 ms` LR latency, whereas `WORKFLOW.md` cites `1,086` combos / `38,010` fits and `0.0054 ms` / `4.4481 ms`. Verify against `experiment/code/results/*.json` before quoting.
8. **Minor duplicate print in `3_fitur/experiment/code/utils/evaluation.py`:** Lines 185–191 print recall, F1, and `classification_report` twice.
9. **Stale paths in `2_fitur/sessions/`:** Historical session logs still mention `2_fitur/logbook/ss/` and `2_fitur/raw/`, which were reorganized into `logbook/{scripts,model,lampiran}/`, `luaran_bima/`, and `archive/`.

## Conventions & Git Rules

- **Stability of `3_fitur/`:** Never rename or move files/directories inside `3_fitur/` without auditing cross-references across `README.md`, `WORKFLOW.md`, `paper_outline_v1.1.md`, `paper_v2/`, `paper_latex_*_v2/`, `paper_reviews_ieee/`, and `sessions/`.
- **Session logs:** Store session logs in each track's folder (`2_fitur/sessions/` or `3_fitur/sessions/`), never at repo root.
- **Writing & LaTeX style (`3_fitur/rules/`):**
  - Markdown (`md_rules.txt`): SPOK clarity, Unicode `×` for dimensions (`224 × 224`), interactive citations `[[N]](06_references.md#refN)`, avoid dev jargon (`Git SHA`).
  - LaTeX (`latex_rules.txt`): IEEE Access conventions, math-mode `224 $\times$ 224`, formal `checkpoint version <hash>`.
  - Citations: `IEEE_citation_guidelines.md`.
- **Language:** Match surrounding document language — Indonesian for BIMA reports, logbooks, `2_fitur/README.md`, and session logs; English for EN manuscripts, IEEE Access responses, and `AGENTS.md`.
- **Gitignore & large files:** Never force-add (`git add -f`) ignored files (`*.pkl`, `*.pt`, `*.joblib`, `*.npy`, `*.npz`, `dataset/`, `models/`, `features/`, `*.zip`, `*.7z`, `resubmission_upload/`, `__pycache__/`, `~$*`).
- **Commit style (from `git log`):** Conventional Commits scoped by track or artifact — e.g. `feat(2_fitur): ...`, `docs(2_fitur): ...`, `fix(review, manuscript): ...`, `chore(git): ...`, `refactor(repo): ...`.
- **No automatic commits:** Do not commit or push unless explicitly requested.
