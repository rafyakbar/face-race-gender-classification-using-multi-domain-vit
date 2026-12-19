# Multi-Domain Vision Transformer Fusion for Intersectional Demographic Classification (`3_fitur`)

Kerangka kerja machine learning empiris untuk klasifikasi demografis interseksional **6 kelas (3 Ras × 2 Gender)** dari citra wajah menggunakan fusi fitur offline dari tiga backbone **Vision Transformer (ViT-Base)** spesifik tugas (**Face Biometrics**, **Facial Emotion**, dan **Facial Age**) pada dataset **DemogPairs**.

[Status Publikasi](#status-publikasi--peer-review) · [Sistem Dual-Benchmark](#sistem-dual-benchmark) · [Metodologi](#kerangka-metodologi) · [Struktur Direktori](#struktur-direktori) · [Reproduksi](#panduan-memulai-cepat--reproduksi) · [Tim Peneliti](#tim-peneliti) · [Sitasi](#sitasi)

> [!IMPORTANT]
> **Revisi IEEE Access Sedang Berjalan (`Access-2026-50857`):**  
> Menyusul keputusan *Reject & Resubmit* pada **20 Oktober 2026** (1 kesempatan resubmisi), trek ini menerapkan protokol **Subject-Disjoint Partitioning** (0% identity leakage) sebagai benchmark utama, uji hipotesis berpasangan (**McNemar & 95% Wilson CI**), serta profiling efisiensi komputasi.

---

## Status Publikasi & Peer Review

- **Jurnal Sasaran:** [IEEE Access](https://ieeeaccess.ieee.org/) (Open Access) — ID Naskah: `Access-2026-50857`
- **Dossier Revisi:** [`paper_reviews_ieee/`](paper_reviews_ieee/) (`Comments.md`, `Response-to-Reviewers.md`, `Response-to-Reviewers_EN.md`, `Resubmission-Checklist.md`, `Request-for-Byline-Change.md`, `paper_latex_v2_en_audit.md`)
- **Panduan Operasional & Aturan Penulisan:**
  - [`WORKFLOW.md`](WORKFLOW.md) — SOP siklus pengembangan naskah 5 tahap
  - [`rules/md_rules.txt`](rules/md_rules.txt), [`rules/latex_rules.txt`](rules/latex_rules.txt), [`rules/IEEE_citation_guidelines.md`](rules/IEEE_citation_guidelines.md)

---

## Sistem Dual-Benchmark

Untuk menjawab kekhawatiran kebocoran identitas (*identity leakage*), repositori ini mempertahankan dua partisi evaluasi secara terpisah:

| Protokol | Partisi | Kebocoran Identitas | Hasil Terbaik | Lokasi Hasil |
| :--- | :--- | :---: | :--- | :--- |
| **Utama: Subject-Disjoint** | `480` subjek latih (`8.640` citra) / `120` subjek uji (`2.160` citra) | **0.00%** | **88.66%** LR Tri / **88.61%** SVM Tri | [`experiment/code/results/`](experiment/code/results/) |
| **Arsip: Subject-Overlap** | Split acak tingkat citra `80:20` (`8.640` / `2.160`) | `100.00%` | **93.70%** SVM Tri / **92.73%** LR Tri | [`experiment/code/archive/`](experiment/code/archive/) |

### 1. Performa Terbaik per Famili Classifier (Subject-Disjoint, N = 2.160)

| Peringkat | Classifier | Skema Fitur Terbaik | Dim | Accuracy | Macro F1 | 95% Wilson CI | Latensi (ms) | Ukuran (MB) | Hyperparameter Utama |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Logistic Regression (LR)** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 2.304 | **88.66%** | **0.8868** | `[87.25%, 89.93%]` | **0.0046** | **0.11** | `C=0.1, solver='saga', MinMaxScaler, pca=None` |
| 2 | **SVM** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 2.304 | **88.61%** | **0.8863** | `[87.20%, 89.88%]` | 4.6785 | 36.60 | `C=10, kernel='rbf', gamma='scale', MinMaxScaler, pca=None` |
| 3 | **Random Forest (RF)** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 2.304 | **85.00%** | 0.8493 | `[83.43%, 86.44%]` | 0.0334 | 6.19 | `n_estimators=200, max_depth=30, max_features='sqrt'` |
| 4 | **Gaussian Naive Bayes (GNB)** | Dual-Domain (`Emotion ⊕ Face`) | 1.536 | **84.31%** | 0.8430 | `[82.71%, 85.78%]` | 0.0088 | 0.78 | `var_smoothing=1.1253e-02, PCA(0.75), MinMaxScaler` |

> [!NOTE]
> Daftar lengkap seluruh **28 model** (4 famili × 7 kombinasi fitur) tersedia di [`experiment/05_results.md`](experiment/05_results.md) dan [`experiment/code/md/`](experiment/code/md/). Untuk GNB, konfigurasi Tri-Domain mencapai `83.61%` (Macro F1: `0.8364`).

### 2. Ablasi Data Leakage: Subject-Overlap vs. Subject-Disjoint

| Classifier | Skema Fitur | Overlap (Arsip) | Disjoint (Utama) | Penurunan |
| :--- | :--- | :---: | :---: | :---: |
| **SVM** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 93.70% | 88.61% | `-5.09 pp` |
| **LR** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 92.73% | 88.66% | `-4.07 pp` |
| **RF** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 86.20% | 85.00% | `-1.20 pp` |
| **GNB** | Tri-Domain (`Face ⊕ Emotion ⊕ Age`) | 85.05% | 83.61% | `-1.44 pp` |

### 3. Uji Signifikansi Statistik & Keadilan (Held-Out Subject-Disjoint)

- **Tri-Domain vs. Single Face (Paired McNemar, koreksi Edwards):**
  - SVM: `+2.45 pp` (+53 citra benar bersih), `p = 3.46 × 10⁻⁶`
  - LR: `+2.27 pp` (+49 citra benar bersih), `p = 6.78 × 10⁻⁶`
- **LR Tri vs. SVM Tri:** Tidak ada perbedaan akurasi signifikan (`p = 1.0000`), namun kepala klasifikasi **LR** jauh lebih cepat (`0.0046 ms` vs `4.6785 ms`) dan lebih ringkas (`0.11 MB` vs `36.60 MB`).
- **Equal Opportunity Difference (EOD = Max − Min Recall):** `9.72 pp` pada kedua model teratas (`White_Males` `94.44%` vs `Black_Females` `84.72%`).

### 4. Perbandingan dengan Studi Terdahulu pada DemogPairs

| Studi | Protokol | Arsitektur | Accuracy | Macro F1 |
| :--- | :--- | :--- | :---: | :---: |
| Putri et al. (*JIEET 2025*) | Subject-Overlap | MD-ViT (Face + Age) + XGBoost | 89.07% | 0.8901 |
| Putri et al. (*ICVEE 2025*) | Subject-Overlap | Dual-ViT (Face + Emotion) + SVM | 92.41% | 0.9238 |
| **Diusulkan (Arsip Overlap)** | Subject-Overlap | Tri-Domain ViT + SVM | **93.70%** | **0.9369** |
| **Diusulkan (Revisi Utama)** | **Subject-Disjoint** | **Tri-Domain ViT + LR** | **88.66%** | **0.8868** |
| **Diusulkan (Revisi Utama)** | **Subject-Disjoint** | **Tri-Domain ViT + SVM** | **88.61%** | **0.8863** |

---

## Kerangka Metodologi

```text
Input Citra Wajah (224 × 224 RGB)
  ├── ViT-Face    (skutaada/VIT-VGGFace)                  ──► 768-D [CLS]
  ├── ViT-Emotion (dima806/facial_emotions_image_detection) ─► 768-D [CLS]
  └── ViT-Age     (dima806/facial_age_image_detection)      ─► 768-D [CLS]
                                                                 │
  Concatenation (Single 768-D / Dual 1.536-D / Tri 2.304-D) ◄────┘
    ▼
  Fold-level Pipeline: MinMaxScaler + PCA (fit hanya pada training fold)
    ▼
  5-Fold Stratified Subject-Disjoint GridSearchCV (LR / SVM / RF / GNB)
    ▼
  Evaluasi 6 Kelas Interseksional (Asian/Black/White × Female/Male)
```

---

## Struktur Direktori

```text
3_fitur/
├── README.md                  # Dokumentasi publik trek 3_fitur (file ini)
├── WORKFLOW.md                # SOP siklus pengembangan naskah
├── paper_outline_v1.0.md      # Outline lama (pra-revisi / subject-overlap)
├── paper_outline_v1.1.md      # Outline aktif (revisi IEEE Access / subject-disjoint)
├── authors.txt / prompts.txt / scopus_query.txt / folder_structure.txt
├── docs/                      # Catatan desain teknis internal
├── experiment/
│   ├── 00_overview.md .. 05_results.md, dataset_demogpairs.md
│   └── code/
│       ├── 1.1_vit-{age,emotion,face}_demogpairs.ipynb
│       ├── 2.{1,2,4,5}.{1..7}_*.ipynb  # SVM (2.1), GNB (2.2), RF (2.4), LR (2.5)
│       ├── 3.{0,1,2}_*.ipynb           # compare, statistical_significance, memory_consumption
│       ├── app.py                      # Demo Gradio (saat ini dual-domain emotion+face)
│       ├── utils/                      # constants, dataset, extraction, evaluation, serialization, display, time_helpers
│       ├── scripts/                    # auto_run_experiments.py, run_gnb_queue.py, run_remaining_queue.py, *.bat
│       ├── results/                    # 28 JSON + 3 log eksekusi (subject-disjoint)
│       ├── md/, images/, times/        # Ringkasan markdown, confusion matrix, waktu ekstraksi
│       ├── dataset/                    # Metadata .txt (folder demogpairs/images/ tidak di-track)
│       └── archive/                    # Baseline subject-overlap (models_old/, notebook_old/, results_old/, md_old/)
├── paper_v1/, paper_v2/       # Naskah modular Markdown (paper_v2/ aktif, 51 sitasi)
├── paper_latex_en/, paper_latex_id/           # Paket LaTeX v1.0
├── paper_latex_en_v2/, paper_latex_id_v2/     # Paket LaTeX aktif v2.0 (ieeeaccess.cls)
├── paper_latex_en_v2_literal/                 # Varian terjemahan literal EN
├── paper_reviews/, paper_reviews_ieee/        # Mock review & dossier resmi IEEE Access
├── paper_submission/, paper_ai_detection/, references/, related_works/, rules/, images/, template/
├── sessions/                  # 16 log sesi kerja (2026-09-06 s.d. 2026-11-23)
└── resubmission_upload/ & resubmission_upload.7z  # Artefak upload (diabaikan .gitignore)
```

> [!WARNING]
> **Jangan merestrukturisasi direktori `3_fitur/` tanpa audit referensi silang.** Banyak berkas saling terhubung di `README.md`, `WORKFLOW.md`, `paper_outline_v1.1.md`, `paper_v2/`, `paper_latex_*_v2/`, `paper_reviews_ieee/`, dan skrip `2_fitur/logbook/scripts/`.

---

## Panduan Memulai Cepat & Reproduksi

### 1. Lingkungan Python (`torch-gpu`)

```bash
conda create -n torch-gpu python=3.11 -y
conda activate torch-gpu
pip install torch torchvision transformers scikit-learn imbalanced-learn joblib pandas numpy pillow matplotlib seaborn tqdm gradio nbconvert
```

> [!NOTE]
> Folder `experiment/code/dataset/demogpairs/images/`, `experiment/code/features/`, dan `experiment/code/models/` saat ini **tidak tersimpan di disk** (diabaikan `.gitignore`). Pulihkan dataset dan jalankan ekstraksi terlebih dahulu sebelum melatih ulang atau menjalankan `app.py`.

### 2. Menjalankan Eksperimen & Analisis

```powershell
# Eksekusi antrean otomatis notebook (melewati JSON yang sudah berisi "test_accuracy")
Set-Location 3_fitur/experiment/code
python scripts/auto_run_experiments.py

# Atau jalankan manual:
# 1) 1.1_vit-{face,emotion,age}_demogpairs.ipynb
# 2) 2.{1,2,4,5}.{1..7}_*.ipynb
# 3) 3.0_compare.ipynb, 3.1_statistical_significance.ipynb, 3.2_memory_consumption.ipynb
```

### 3. Kompilasi Naskah LaTeX (`paper_latex_en_v2/`)

```powershell
Push-Location "3_fitur/paper_latex_en_v2"
pdflatex -interaction=nonstopmode access.tex
bibtex access
pdflatex -interaction=nonstopmode access.tex
pdflatex -interaction=nonstopmode access.tex
Pop-Location
```

Prosedur yang sama berlaku untuk `paper_latex_id_v2/` dan `paper_latex_en_v2_literal/`.

---

## Tim Peneliti

| Penulis | Afiliasi | Peran | ORCID |
| :--- | :--- | :--- | :--- |
| **Dr. Ir. Ricky Eka Putra, S.Kom., M.Kom.** | Universitas Negeri Surabaya | Penulis Korespondensi (`rickyeka@unesa.ac.id`) | [0000-0002-5515-7967](https://orcid.org/0000-0002-5515-7967) |
| **Rezky Arisanti Putri, S.Kom., M.Kom.** | Universitas Negeri Surabaya | Penulis | [0009-0000-8021-1833](https://orcid.org/0009-0000-8021-1833) |
| **Dr. Yuni Yamasari, S.Kom., M.Kom.** | Universitas Negeri Surabaya | Penulis | [0000-0001-9719-3491](https://orcid.org/0000-0001-9719-3491) |
| **Rafy Aulia Akbar, S.Kom., M.Kom.** | Universitas Negeri Surabaya | Penulis | [0009-0003-6991-0694](https://orcid.org/0009-0003-6991-0694) |
| **Assoc. Prof. Dr. Shukor Sanim Mohd Fauzi** | Universiti Teknologi MARA (`shukorsanim@uitm.edu.my`) | Penulis | [0000-0003-4333-7853](https://orcid.org/0000-0003-4333-7853) |

---

## Sitasi

```bibtex
@article{putra2026multidomain,
  title={Multi-Domain Vision Transformer Fusion for Intersectional Demographic Classification from Facial Images},
  author={Putra, Ricky Eka and Putri, Rezky Arisanti and Yamasari, Yuni and Akbar, Rafy Aulia and Mohd Fauzi, Shukor Sanim},
  journal={IEEE Access},
  year={2026}
}

@inproceedings{hupont2019demogpairs,
  title={DemogPairs: Quantifying the Impact of Demographic Imbalance in Deep Face Recognition},
  author={Hupont, Isabelle and Fernandez, Carles},
  booktitle={2019 14th IEEE International Conference on Automatic Face \& Gesture Recognition (FG 2019)},
  pages={1--7},
  year={2019},
  doi={10.1109/FG.2019.8756625}
}
```
