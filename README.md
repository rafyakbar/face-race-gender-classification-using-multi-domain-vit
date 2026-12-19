# Face Race and Gender Classification Using Multi-Domain ViT

Penelitian klasifikasi demografis interseksional 6 kelas (**3 Ras × 2 Gender**) dari citra wajah menggunakan fusi fitur offline dari **Vision Transformer (ViT-Base)** multi-domain pada dataset **DemogPairs** (`10.800` citra, `600` subjek unik, `1.800` citra per kelas).

> [!IMPORTANT]
> Repositori ini memuat **dua trek penelitian terpisah** dengan protokol evaluasi yang berbeda. **Jangan mencampur metrik antar trek**: `2_fitur/` melaporkan baseline *image-level stratified split* (`92.08%`), sedangkan `3_fitur/` melaporkan benchmark utama *subject-disjoint* tanpa kebocoran identitas (`88.66%` LR / `88.61%` SVM) alongside arsip *subject-overlap* (`93.70%`).

---

## Ringkasan Trek Penelitian

| Trek | Fusi Fitur | Protokol Evaluasi | Hasil Utama | Target Publikasi & Luaran |
| :--- | :--- | :--- | :--- | :--- |
| **[`2_fitur/`](2_fitur/README.md)** | Dual-Domain (`ViT-Emotion` + `ViT-Age`, `1.536-D`) + SVM | Image-level stratified 80:20 (`8.640` / `2.160`, `random_state=42`) | **92.08%** Akurasi (`1.989/2.160`, CV `90.17%`) | JEEEMI 2027 (EN/ID), Laporan Kemajuan & Poster BIMA 2026, Logbook (`SS-01`–`SS-10`), Video Profil |
| **[`3_fitur/`](3_fitur/README.md)** | Tri-Domain (`ViT-Face` + `ViT-Emotion` + `ViT-Age`, `2.304-D`) + LR/SVM/RF/GNB | **Utama:** Subject-disjoint 80:20 (`480` / `120` subjek, 0% leakage)<br>**Arsip:** Subject-overlap | **88.66%** LR / **88.61%** SVM (subject-disjoint)<br>Arsip overlap: **93.70%** SVM | Revisi IEEE Access (`Access-2026-50857`), 34 notebook aktif, paket LaTeX EN/ID, dossier peer review |

### Backbone Vision Transformer (Hugging Face)

| Domain | Checkpoint | Dimensi (`[CLS]`) | Peran Representasi |
| :--- | :--- | :---: | :--- |
| **ViT-Face** | `skutaada/VIT-VGGFace` | `768-D` | Geometri kraniofasial statis & biometrik wajah |
| **ViT-Emotion** | `dima806/facial_emotions_image_detection` | `768-D` | Petunjuk ekspresi afektif dinamis |
| **ViT-Age** | `dima806/facial_age_image_detection` | `768-D` | Morfologi penuaan & tekstur wajah |

---

## Struktur Repositori

```text
face-race-gender-classification-using-multi-domain-vit/
├── README.md        # Indeks utama repositori (file ini)
├── AGENTS.md        # Panduan konteks & aturan kerja untuk agen AI
├── .gitignore       # Aturan ignore (*.pkl, dataset, models/, features/, *.7z/*.zip, resubmission_upload/)
├── .agents/         # Skill lokal review & revisi naskah (ar-paper-reviewer, ar-paper-revision*)
├── 2_fitur/         # Trek dual-domain: manuskrip JEEEMI, luaran BIMA, logbook, video profil, arsip JRC
└── 3_fitur/         # Trek tri-domain: eksperimen utama, 34 notebook, paper_v2, LaTeX EN/ID, review IEEE
```

## Memulai Cepat

- **Dokumentasi `2_fitur/`:** Lihat [2_fitur/README.md](2_fitur/README.md) untuk pipeline dual-domain, status migrasi JEEEMI, perintah rebuild logbook, dan demo Gradio (`SS-09`).
- **Dokumentasi `3_fitur/`:** Lihat [3_fitur/README.md](3_fitur/README.md) dan [3_fitur/WORKFLOW.md](3_fitur/WORKFLOW.md) untuk hasil benchmark 28 model, reproduksi notebook, serta kompilasi LaTeX IEEE Access.
- **Panduan Agen AI:** Lihat [AGENTS.md](AGENTS.md) untuk konvensi lintas trek, toolchain terverifikasi, dan daftar catatan teknis.

> [!NOTE]
> Berkas biner besar seperti bobot model (`*.pkl`), gambar dataset (`dataset/demogpairs/images/`), fitur ter-ekstraksi (`features/`), serta paket unggahan (`resubmission_upload/`, `*.7z`, `*.zip`) dikecualikan dari Git melalui [`.gitignore`](.gitignore).

## Sitasi

Jika Anda menggunakan repositori atau temuan ini, silakan rujuk dataset DemogPairs dan naskah utama kami:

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
