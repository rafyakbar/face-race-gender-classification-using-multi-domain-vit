# Cross-Domain ViT Feature Fusion for Race and Gender Classification (`2_fitur`)

Workspace for the **dual-domain Vision Transformer (ViT) + SVM** facial demographic classification study (`ViT-Emotion` + `ViT-Age`, `1,536-D`) on **DemogPairs**, housing the JEEEMI journal drafts, Scopus reference audit, BIMA 2026 progress report, research poster, and automated logbook evidence (`SS-01`–`SS-10`).

[Overview](#overview) · [Method & Results](#method--results) · [Workspace Structure](#workspace-structure) · [Common Commands](#common-commands) · [JEEEMI Migration Status](#jeeemi-migration-status) · [Authors](#authors)

> [!IMPORTANT]
> **Active Milestone — JEEEMI 2027 Manuscript Formatting:**  
> The primary Indonesian journal manuscript has been migrated from the earlier JRC format ([`manuskrip/jrc/`](manuskrip/jrc/)) into [`manuskrip/jeeemi/template-JEEEMI2027.docx`](manuskrip/jeeemi/template-JEEEMI2027.docx), with the latest verified draft at [`Draft ID - JEEEMI ... v1.3.docx`](manuskrip/jeeemi/Draft%20ID%20-%20JEEEMI%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v1.3.docx) following [`aturan_penulisan_jeeemi.txt`](manuskrip/jeeemi/aturan_penulisan_jeeemi.txt). The **BIMA 2026 progress report** and **research poster** are complete and synchronized with `Draft ID - JRC v2.0`.

---

## Overview

This track pairs two frozen pretrained ViT-Base backbones with a tuned Support Vector Machine (SVM) on the balanced **DemogPairs** benchmark (`10,800` images, `6` race–gender classes, `1,800` images/class):

- **Offline frozen `[CLS]` embeddings:** No ViT fine-tuning required; extracts `768-D` representations from `ViT-Emotion` and `ViT-Age`.
- **Compact `1,536-D` fusion:** Concatenates dynamic expression cues (`ViT-Emotion`) with facial aging morphology (`ViT-Age`).
- **GridSearchCV optimization:** Evaluates `288` SVM configurations (scaling, PCA, kernel, `C`, `gamma`, `degree`) via 5-fold stratified CV.
- **Synchronized deliverables:** Numbers, tables, confusion matrix cells, citations, BIMA report metrics, and poster visuals are kept aligned.

> [!NOTE]
> Metrics in `2_fitur/` use the **image-level stratified 80:20 split** (`8,640` train / `2,160` test, `random_state=42`). Do not mix these numbers with [`3_fitur/`](../3_fitur/README.md), which evaluates a **subject-disjoint tri-domain** benchmark.

---

## Method & Results

### Pipeline

```text
DemogPairs (10,800 RGB faces, 224x224, 6 classes @ 1,800/class)
  ├── ViT-Emotion (dima806/facial_emotions_image_detection) ──► 768-D [CLS]
  └── ViT-Age     (dima806/facial_age_image_detection)      ──► 768-D [CLS]
                                                                  │
  Concatenation (1,536-D) ◄───────────────────────────────────────┘
    ▼
  Stratified 80:20 Split (8,640 train / 2,160 test; random_state=42)
    ▼
  5-Fold Stratified GridSearchCV (288 configs; best: RBF, C=10, gamma=scale, no PCA/scaler)
    ▼
  Test Evaluation: 92.08% Accuracy (1,989 correct / 171 misclassified)
```

### Ablation & Baseline Comparison (DemogPairs Test Set, N = 2,160)

| Approach | Feature Dim | Accuracy | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `Age + SVM` (Single-Domain) | 768 | 87.64% | 87.67% | 87.64% | 87.65% |
| `MD-ViT` (Putri et al., 2025 Baseline) | 1,536 | 89.07% | 89.09% | 89.07% | 89.06% |
| `Emotion + SVM` (Single-Domain) | 768 | 90.19% | 90.20% | 90.19% | 90.17% |
| **Proposed (`Emotion + Age` Fusion + SVM)** | **1,536** | **92.08%** | **92.10%** | **92.08%** | **92.09%** |

Best configuration: `SVC(kernel="rbf", C=10, gamma="scale", degree=2, tol=0.001, probability=True)`. Mean 5-fold CV accuracy is **90.17%** (`[90.97%, 90.62%, 89.41%, 90.22%, 89.64%]`), outperforming `MD-ViT` (`89.07%`) by **+3.01 percentage points**.

---

## Workspace Structure

```text
2_fitur/
├── README.md                  # Track documentation (this file)
├── biografi.md                # 5-author Indonesian biographies for JEEEMI Author Biography section
├── prompts.txt                # Chronological prompt & audit decision log
├── images/                    # Author portrait photos (author_*.jpg, 5 files)
├── manuskrip/                 # Active manuscript drafts
│   ├── jeeemi/                # JEEEMI drafts (Draft ID - JEEEMI v1.0–v1.3, Draft ID/EN v1.x),
│   │   │                      #   template-JEEEMI2027.docx, aturan.txt, aturan_penulisan_jeeemi.txt,
│   │   │                      #   Proposed Method v1.2.{0,1,2}.{png,pptx}, backup/
│   │   └── referensi/         # references.txt & audit_references.md (86-ref Scopus audit)
│   └── jrc/                   # Validated JRC v2.0 source manuscripts (EN & ID)
├── luaran_bima/               # BIMA 2026 progress report, poster PPTX, PDP/PPS proposal
├── logbook/
│   ├── generate_logbook.py    # Builds Logbook Rezky 2 Fitur.xlsx
│   ├── generate_logbook_docx_pdf.py  # Builds Logbook .docx + SS-*.docx/pdf (Word COM)
│   ├── Logbook Rezky 2 Fitur.{docx,xlsx}
│   ├── scripts/               # SS-02..SS-07, SS-09, SS-10 Python generators & Gradio demo
│   ├── ss/                    # Cached model clf_demogpairs_svm_vit-emotion-age_SVC.pkl (gitignored)
│   └── lampiran/              # 39 evidence files (DOC-01..02, SS-01..SS-10, SS-10_Percobaan_*)
├── video_profil/              # Official video rules, guides, and prompts
├── sessions/                  # Session logs for the 2-feature track
├── chat/                      # Internal notes and logbook screenshot reference
├── backup/                    # Secondary backup copy of Draft ID - JEEEMI v1.0.docx
├── paper/                     # Empty placeholder directory
└── archive/
    └── template/              # Official BIMA/poster templates & legacy 3-feature report
```

### Key Deliverables

| Artifact | Status / Notes | Path |
| :--- | :--- | :--- |
| **JEEEMI Manuscript (ID)** | Latest formatted draft (`13` pages, `template-JEEEMI2027.docx`, 5-author bios + photos, 10 pt Cambria Math, booktabs tables, 10–12w captions) | [`manuskrip/jeeemi/Draft ID - JEEEMI ... v1.3.docx`](manuskrip/jeeemi/Draft%20ID%20-%20JEEEMI%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v1.3.docx) |
| **JEEEMI Writing Checklist** | Compact Indonesian summary of formatting rules distilled from `aturan.txt`, `template-JEEEMI2027.docx`, and `v1.3` | [`manuskrip/jeeemi/aturan_penulisan_jeeemi.txt`](manuskrip/jeeemi/aturan_penulisan_jeeemi.txt) |
| **BIMA Progress Report** | Final Indonesian report synced with `Draft ID v2.0` (9 verified `[1]`–`[9]` refs) | [`luaran_bima/Laporan Kemajuan 2026 2 fitur - Rezky.docx`](luaran_bima/Laporan%20Kemajuan%202026%202%20fitur%20-%20Rezky.docx) |
| **Research Poster** | Two-slide A4 UNESA/BIMA poster (*Penelitian Tesis Magister*, TKT 3) | [`luaran_bima/Poster 2 fitur - Rezky.pptx`](luaran_bima/Poster%202%20fitur%20-%20Rezky.pptx) |
| **JRC Source Drafts (EN / ID)** | Validated 2-feature manuscripts (`8` equations, `6` tables, `3` figures, `86` refs) | [`manuskrip/jrc/`](manuskrip/jrc/) |
| **Scopus Reference Audit** | CrossRef/OpenAlex/Scopus audit for `86` entries in `references.txt` | [`manuskrip/jeeemi/referensi/audit_references.md`](manuskrip/jeeemi/referensi/audit_references.md) |
| **BIMA Logbook & Evidence** | Excel/Word logbook + `SS-01`–`SS-10` & `DOC-01`–`DOC-02` attachments | [`logbook/Logbook Rezky 2 Fitur.docx`](logbook/Logbook%20Rezky%202%20Fitur.docx) |

---

## Common Commands

Run from repository root in PowerShell:

```powershell
# Syntax-check all logbook Python scripts
$files = Get-ChildItem "2_fitur/logbook/*.py","2_fitur/logbook/scripts/*.py" | Select-Object -ExpandProperty FullName
python -m py_compile $files

# Rebuild Excel & Word/PDF logbooks (Word COM required on Windows)
python 2_fitur/logbook/generate_logbook.py
python 2_fitur/logbook/generate_logbook_docx_pdf.py

# Launch interactive Gradio demo (SS-09) or capture screenshots (SS-09 / SS-10)
python 2_fitur/logbook/scripts/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py --serve
python 2_fitur/logbook/scripts/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py
python 2_fitur/logbook/scripts/SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.py
```

The underlying extraction and archived `92.08%` image-level split notebooks live in [`../3_fitur/`](../3_fitur/README.md):

- Extraction: [`1.1_vit-emotion_demogpairs.ipynb`](../3_fitur/experiment/code/1.1_vit-emotion_demogpairs.ipynb), [`1.1_vit-age_demogpairs.ipynb`](../3_fitur/experiment/code/1.1_vit-age_demogpairs.ipynb)
- Archived SVM baseline: [`2.1.5_svm_vit-emotion-age_demogpairs.ipynb`](../3_fitur/experiment/code/archive/notebook_old/2.1.5_svm_vit-emotion-age_demogpairs.ipynb), [`demogpairs_svm_vit-emotion-age_SVC.json`](../3_fitur/experiment/code/archive/results_old/demogpairs_svm_vit-emotion-age_SVC.json)

---

## JEEEMI Migration Status

> [!NOTE]
> **Indonesian Draft (`v1.3`) Verified:** [`manuskrip/jeeemi/Draft ID - JEEEMI ... v1.3.docx`](manuskrip/jeeemi/Draft%20ID%20-%20JEEEMI%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v1.3.docx) (`13` pages) exports cleanly via Microsoft Word COM with no repair prompts. Prior drafts (`v1.0`–`v1.2`) are preserved untouched in the same directory. The earlier `Draft EN - JEEEMI ... v1.0/v2.0.docx` files are no longer present in `manuskrip/jeeemi/` (source EN drafts remain at `Draft EN v1.3.2–v1.3.3.docx`).

Summary of alignment with [`manuskrip/jeeemi/template-JEEEMI2027.docx`](manuskrip/jeeemi/template-JEEEMI2027.docx), [`aturan.txt`](manuskrip/jeeemi/aturan.txt), and [`audit_references.md`](manuskrip/jeeemi/referensi/audit_references.md):

| Requirement | Template Rule | Current Status (`Draft ID - JEEEMI v1.3`) |
| :--- | :--- | :--- |
| **XML & Layout** | Preserve headers/footers/margins; 1-col → 2-col → 1-col; `Enter 1` before chapters & end sections | **Done** — Verified OOXML + clean 13-page PDF export; `Enter 1` before all H1 (`I.`–`V.`) and 11 end sections |
| **Typography & Equations** | Arial body (`0.5 cm` indent after 1st paragraph); Word OMML `Cambria Math` 10 pt non-bold; black eq. numbers | **Done** — Ruler/indents matched, numbered contributions `1.`–`4.`, all `11` equations `Cambria Math` 10 pt non-bold |
| **Objects & Links** | Max `2` figs/tables per page; Text Box for wide objects; justify 10–12w EN captions; blue labels/links, black citation commas | **Done** — All `9` captions justified (11–12 EN words), `0.5 pt` booktabs tables, `Table 4` unclipped, active blue URLs in `Data Availability` |
| **Author Biographies** | Separate 1-column section with portrait photos and bios | **Done** — All 5 authors from [`biografi.md`](biografi.md) & [`images/author_*.jpg`](images/) aligned on Page 13 |
| **References (`86` entries)** | >= `50` active Scopus journals (<= 5 years), complete DOIs | **Pending Cleanup** — Per [`audit_references.md`](manuskrip/jeeemi/referensi/audit_references.md) (audited on `Draft ID v1.1`): `28` Priority-1 issues (`[17]` discontinued, `[18]`/`[40]` non-Scopus, `[66]` dead DOI, `5` pre-2022, `20` irrelevant), `82/86` missing page/article numbers; only `23` fully clean |

---

## Authors

| Author | Affiliation | Manuscript Role | BIMA Role | ORCID |
| :--- | :--- | :--- | :--- | :--- |
| **Rezky Arisanti Putri** | Universitas Negeri Surabaya | First Author | Member (*Anggota*) | [0009-0000-8021-1833](https://orcid.org/0009-0000-8021-1833) |
| **Ricky Eka Putra** | Universitas Negeri Surabaya | Corresponding Author (`rickyeka@unesa.ac.id`) | Lead (*Ketua*) | [0000-0002-5515-7967](https://orcid.org/0000-0002-5515-7967) |
| **Yuni Yamasari** | Universitas Negeri Surabaya | Co-author | Member (*Anggota*) | [0000-0001-9719-3491](https://orcid.org/0000-0001-9719-3491) |
| **Rafy Aulia Akbar** | Universitas Negeri Surabaya | Co-author | — | [0009-0003-6991-0694](https://orcid.org/0009-0003-6991-0694) |
| **Shukor Sanim Mohd Fauzi** | Universiti Teknologi MARA (`shukorsanim@uitm.edu.my`) | Co-author | — | [0000-0003-4333-7853](https://orcid.org/0000-0003-4333-7853) |
