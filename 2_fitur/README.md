# Cross-Domain ViT Feature Fusion for Race and Gender Classification (`2_fitur`)

Workspace for the **dual-domain Vision Transformer (ViT) + SVM** facial demographic classification study (`ViT-Emotion` + `ViT-Age`, `1,536-D`), housing the journal manuscripts, Scopus reference audits, BIMA *Penelitian Tesis Magister* progress report, and UNESA research poster.

[Overview](#overview) · [Method & Benchmark Results](#method--benchmark-results) · [Workspace Structure](#workspace-structure) · [JEEEMI Migration Status](#jeeemi-migration-status) · [Experiments](#experiments) · [Authors](#authors)

> [!IMPORTANT]
> **Active Milestone — JRC to JEEEMI Migration:**  
> The primary journal manuscript is transitioning from the earlier JRC format ([`raw/Draft EN - JRC ... v2.0.docx`](raw/Draft%20EN%20-%20JRC%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v2.0.docx)) to the official [`template-JEEEMI2027.docx`](raw/template-JEEEMI2027.docx) format before Scopus submission. The **BIMA 2026 progress report** and **research poster** are completed and synchronized with [`raw/Draft ID - JRC ... v2.0.docx`](raw/Draft%20ID%20-%20JRC%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v2.0.docx).

---

## Overview

Single-domain facial representations often struggle to separate demographic cues under varying facial expressions and aging patterns. This workspace tracks deliverables for a lightweight **two-domain cross-domain fusion** pipeline that pairs frozen pretrained ViT feature extractors with a tuned Support Vector Machine (SVM) on the balanced **DemogPairs** benchmark (`10,800` images, `6` race–gender classes).

Key characteristics of this 2-feature track:

- **No ViT fine-tuning required:** Extracts fixed `768-D` `[CLS]` embeddings offline from two complementary pretrained backbones.
- **Compact `1,536-D` representation:** Concatenates dynamic expression cues (`ViT-Emotion`) with stable facial morphology (`ViT-Age`).
- **Exhaustive SVM optimization:** Evaluates `288` configurations across scaling, PCA, kernels, `C`, `gamma`, and `degree` via 5-fold stratified `GridSearchCV`.
- **Aligned academic outputs:** Keeps numbers, tables, confusion matrix cells, citations, BIMA report metrics, and poster visuals strictly synchronized.

---

## Method & Benchmark Results

### Pipeline Overview

```text
DemogPairs (10,800 RGB faces, 224x224, 6 classes @ 1,800/class)
  │
  ├──► ViT-Emotion (dima806/facial_emotions_image_detection) ──► 768-D [CLS]
  └──► ViT-Age     (dima806/facial_age_image_detection)      ──► 768-D [CLS]
                                                                    │
       Concatenation (1,536-D) ◄────────────────────────────────────┘
         │
         ▼
       Stratified 80:20 Split (8,640 train / 2,160 test; random_state=42)
         │
         ▼
       5-Fold CV GridSearchCV (288 configs; best: RBF, C=10, gamma=scale, no PCA/scaler)
         │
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

> [!NOTE]
> Mean 5-fold cross-validation accuracy for the winning SVM configuration (`RBF`, `C=10`, `gamma=scale`, `pca=None`, `scaler=None`) is **90.17%** across folds `[90.97%, 90.62%, 89.41%, 90.22%, 89.64%]`. Compared to the `MD-ViT` baseline (`89.07%`), the proposed fusion yields a **+3.01 percentage point** gain.

---

## Workspace Structure

```text
2_fitur/
├── Draft EN - JEEEMI - ... - v1.0.docx    # Initial JRC->JEEEMI conversion (needs XML rebuild)
├── Draft EN - JEEEMI - ... - v2.0.docx    # Early JEEEMI v2 template stub (title/abstract only)
├── Laporan Kemajuan 2026 2 fitur - Rezky.docx
├── Poster 2 fitur - Rezky.pptx
├── prompts.txt                            # Chronological prompt and audit decision log
├── README.md                              # Project documentation (this file)
└── raw/
    ├── Draft EN - JRC - ... - v2.0.docx   # Validated English JRC manuscript (12 pp., 86 refs)
    ├── Draft ID - JRC - ... - v2.0.docx   # Validated Indonesian JRC source draft
    ├── template-JEEEMI2027.docx           # Official JEEEMI 2027 Word template (8 editor comments)
    ├── audit_references.txt               # Scopus indexing & metadata audit of all 86 citations
    ├── references.txt                     # Extracted numbered bibliography [1]-[86]
    ├── Laporan Kemajuan 2026 - Rezky.docx # Prior 3-feature report used as formatting reference
    ├── Template Laporan Kemajuan 2026.docx# BIMA progress report Word template
    └── Poster_edit.pptx                   # UNESA/BIMA poster PowerPoint template
```

### Key Deliverables

| Artifact | Purpose & Current State | File |
| :--- | :--- | :--- |
| **BIMA Progress Report** | Final Indonesian progress report synchronized with `Draft ID v2.0` (2-feature pipeline, comma decimals, 9 verified `[1]`–`[9]` citations, working bookmarks). | [`Laporan Kemajuan 2026 2 fitur - Rezky.docx`](Laporan%20Kemajuan%202026%202%20fitur%20-%20Rezky.docx) |
| **Research Poster** | Two-slide A4 UNESA/BIMA poster (*Penelitian Tesis Magister*, TKT 3, 3 team members, Python-generated composite chart, Scopus draft target). | [`Poster 2 fitur - Rezky.pptx`](Poster%202%20fitur%20-%20Rezky.pptx) |
| **JRC Manuscripts (ID / EN)** | Clean 2-feature source manuscripts (`10,800` DemogPairs images, `8` equations, `6` tables, `3` figures, `86` references). | [`raw/Draft EN - JRC ... v2.0.docx`](raw/Draft%20EN%20-%20JRC%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v2.0.docx) |
| **Scopus Reference Audit** | Audits all `86` citations in [`raw/references.txt`](raw/references.txt) for active Scopus journal indexing, DOIs, and CrossRef metadata anomalies. | [`raw/audit_references.txt`](raw/audit_references.txt) |
| **Prompt Log** | Tracks instructions, author profiles/ORCIDs, and audit confirmations across report, poster, and manuscript tasks. | [`prompts.txt`](prompts.txt) |

---

## JEEEMI Migration Status

> [!WARNING]
> **Known File Issues Before Editing:**  
> - [`Draft EN - JEEEMI ... v1.0.docx`](Draft%20EN%20-%20JEEEMI%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v1.0.docx) contains the migrated body, tables, photos, and biographies, but triggers Word's *"unreadable content"* recovery prompt (duplicate bookmark ID `0` and copied JRC XML/drawing wrappers).  
> - [`Draft EN - JEEEMI ... v2.0.docx`](Draft%20EN%20-%20JEEEMI%20-%20Cross-Domain%20Feature%20Fusion%20of%20Emotion%20and%20Age%20Representations%20Using%20ViT%20for%20Race%20and%20Gender%20Classification%20-%20v2.0.docx) opens cleanly in Word, but only the title, authors, and abstract were updated while the body still retains placeholder template content.

Based on the `8` editor comments embedded in [`raw/template-JEEEMI2027.docx`](raw/template-JEEEMI2027.docx), the final JEEEMI submission rebuild must satisfy:

| Requirement | Template Rule | Current Gap in `v1.0` |
| :--- | :--- | :--- |
| **XML & Layout Integrity** | Preserve template headers, footers, margins; remove editor comments | Bookmark ID collision triggers Word error dialog |
| **Introduction** | Problem, SOTA, gap, proposed method, aim, **4 contributions**, **paper structure** | Only 3 contribution bullets; missing paper structure paragraph |
| **Objects & Links** | Max `2` figures/tables per page; Text Box for wide objects; Dark Blue bookmark links (no underline) for `Fig.`, `Table`, `Eq.`, `[X]` | Dark Blue text applied to `[X]` without internal bookmark hyperlinks; Eq. `(2)`–`(5)` stacked on one line |
| **Discussion** | At least **2 pages** (deep interpretation, SOTA comparison, **limitations**, **implications**) | Currently ~`511` words (~0.5 page); limitations placed in Conclusion |
| **Conclusion** | **Single paragraph** (re-stated aim, numeric findings, future work) | Currently 3 paragraphs including limitations |
| **References** | At least **50 references**, active Scopus journals ($\le$ 5 years old), complete DOI, Mendeley | [`raw/audit_references.txt`](raw/audit_references.txt) flags `8` non-Scopus/discontinued/404-DOI entries and `12` metadata anomalies across `86` refs |
| **Biographies & Cover** | Official author photos + $\ge$ 100-word bios; `660 x 295 px` cover image slot | Author bios (`100`–`110` words) and photos present; cover image pending |

---

## Experiments

This folder intentionally focuses on publication and grant deliverables rather than duplicating source code. The underlying training scripts, notebooks, and serialized SVM evaluation records for the dual-domain `vit-emotion-age` configuration live in the sibling [`3_fitur`](../3_fitur/README.md) archive:

- **Feature Extraction:** [`1.1_vit-emotion_demogpairs.ipynb`](../3_fitur/experiment/code/1.1_vit-emotion_demogpairs.ipynb) and [`1.1_vit-age_demogpairs.ipynb`](../3_fitur/experiment/code/1.1_vit-age_demogpairs.ipynb)
- **Archived Image-Split Baseline (`92.08%` SVM):** [`2.1.5_svm_vit-emotion-age_demogpairs.ipynb`](../3_fitur/experiment/code/archive/notebook_old/2.1.5_svm_vit-emotion-age_demogpairs.ipynb) and [`demogpairs_svm_vit-emotion-age_SVC.json`](../3_fitur/experiment/code/archive/results_old/demogpairs_svm_vit-emotion-age_SVC.json)

> [!TIP]
> To reproduce the `2_fitur` metrics, use the archived image-level stratified `80:20` pipeline results above; [`3_fitur`](../3_fitur/README.md) itself has since moved to a subject-disjoint tri-domain benchmark.

---

## Authors

| Author | Affiliation | Role (Manuscript) | Role (BIMA Grant / Poster) | ORCID |
| :--- | :--- | :--- | :--- | :--- |
| **Rezky Arisanti Putri** | Universitas Negeri Surabaya | First Author | Member (*Anggota*) | [0009-0000-8021-1833](https://orcid.org/0009-0000-8021-1833) |
| **Ricky Eka Putra** | Universitas Negeri Surabaya | Corresponding Author (`rickyeka@unesa.ac.id`) | Lead (*Ketua*) | [0000-0002-5515-7967](https://orcid.org/0000-0002-5515-7967) |
| **Yuni Yamasari** | Universitas Negeri Surabaya | Co-author | Member (*Anggota*) | [0000-0001-9719-3491](https://orcid.org/0000-0001-9719-3491) |
| **Rafy Aulia Akbar** | Universitas Negeri Surabaya | Co-author | — | [0009-0003-6991-0694](https://orcid.org/0009-0003-6991-0694) |
| **Shukor Sanim Mohd Fauzi** | Universiti Teknologi MARA (`shukorsanim@uitm.edu.my`) | Co-author | — | [0000-0003-4333-7853](https://orcid.org/0000-0003-4333-7853) |
