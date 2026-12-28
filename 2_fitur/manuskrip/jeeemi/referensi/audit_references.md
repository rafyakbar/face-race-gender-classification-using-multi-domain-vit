# Audit Referensi Komprehensif — `Draft ID v1.1.docx` (Target JEEEMI 2027)

- **Naskah diaudit:** `Draft ID v1.1.docx` (**86** referensi, `[1]`–`[86]`)
- **Metode verifikasi:** CrossRef API, OpenAlex API, DOI Handle API, laman penerbit/OJS, serta pengecekan indeksasi Scopus & ScimagoJR per 2026 melalui 4 auditor paralel (`relevansi [1]–[43]`, `relevansi [44]–[86]`, `Scopus/metadata [1]–[43]`, `Scopus/metadata [44]–[86]`).
- **Acuan JEEEMI (`aturan.txt`):** ≥ 50 referensi, jurnal terindeks Scopus aktif (bukan prosiding/konferensi), usia terbitan ≤ 5 tahun (untuk JEEEMI 2027 → **2022–2027**), serta seluruh referensi wajib memiliki DOI aktif dan metadata lengkap.

[Ringkasan Eksekutif](#ringkasan-eksekutif) · [1. Scopus, Konferensi & Usia](#1-status-scopus-publikasi-konferensi--usia-terbitan--5-tahun) · [2. Relevansi Paragraf vs Isi](#2-audit-relevansi-paragraf-vs-isi-asli-paper) · [3. DOI & Metadata](#3-audit-validitas-doi--kelengkapan-metadata) · [4. Prioritas Tindak Lanjut](#4-prioritas-tindak-lanjut) · [5. Judul Referensi Bermasalah](#5-daftar-judul-referensi-bermasalah)

---

## Ringkasan Eksekutif

> [!WARNING]
> Dari **86 referensi**, ditemukan **28 referensi Prioritas 1** (26 non-*Related Works* + 2 *Related Works* `[17]`, `[18]`) yang bermasalah berat pada relevansi, indeksasi Scopus, jenis publikasi, DOI mati, atau usia terbitan > 5 tahun. Hanya **23 referensi** yang bersih total secara substansi sekaligus memenuhi seluruh syarat sumber JEEEMI 2027.

| Dimensi Audit | Jumlah | Rincian Nomor |
| :--- | :---: | :--- |
| **Scopus Aktif — Regular Journal** | 80 / 86 | Bersih status jurnal *(catatan: `[5]`, `[57]` delisted WoS Okt 2024, tetap aktif Scopus Q1)* |
| **Non-Scopus / Discontinued / Book Series** | 4 / 86 | Non-Scopus: `[18]`* (RW/SINTA 4), `[40]` (SCIRP); Discontinued Scopus: `[17]`* (RW/ETASR); Book Series: `[23]` |
| **Konferensi / Edisi Konferensi** | 2 / 86 | 0 prosiding murni; **2 conference journal-track/special section:** `[11]` (ACM CSCW1), `[37]` (IEEE PacificVis) |
| **Usia > 5 Tahun (terbitan ≤ 2021)** | 5 / 86 | `[32]`, `[54]`, `[74]`, `[76]`, `[77]` *(borderline: `[1]` online 2021 / cetak Apr 2022)* |
| **DOI Mati (HTTP 404 CrossRef & `doi.org`)** | 1 / 86 | `[66]` (`10.18196/jrc.v5i5.22546` tidak pernah disetor ke CrossRef) |
| **Relevansi — TIDAK RELEVAN** | 20 / 86 | `[11]`, `[20]`, `[22]`, `[25]`, `[27]`, `[32]`, `[48]`, `[49]`, `[52]`, `[53]`, `[57]`, `[63]`, `[64]`, `[69]`, `[70]`, `[75]`, `[76]`, `[77]`, `[84]`, `[86]` |
| **Relevansi — LEMAH / KURANG TEPAT** | 38 / 86 | `[10]`, `[13]`, `[14]`, `[21]`, `[23]`, `[24]`, `[26]`, `[31]`, `[33]`–`[36]`, `[38]`–`[40]`, `[42]`, `[45]`, `[50]`, `[51]`, `[55]`, `[56]`, `[58]`–`[62]`, `[66]`–`[68]`, `[71]`, `[72]`, `[78]`–`[83]`, `[85]` |
| **Relevansi — RELEVAN** | 28 / 86 | `[1]`–`[9]`, `[12]`, `[15]`–`[19]`, `[28]`–`[30]`, `[37]`, `[41]`, `[43]`, `[44]`, `[46]`, `[47]`, `[54]`, `[65]`, `[73]`, `[74]` |
| **Metadata Halaman (`pp.` / `Art. no.`) Hilang** | 82 / 86 | Hanya `[19]`, `[25]`, `[70]`, `[83]` yang mencantumkan halaman/nomor artikel |

> [!NOTE]
> Tanda `*` (`[Related Works]`) menandakan referensi berada di seksi *Related Works* (`[15]`–`[19]`), namun juga muncul di *Introduction* (`[15]`–`[19]`) dan *Results & Discussion* (`[18]`).

---

## 1. Status Scopus, Publikasi Konferensi, & Usia Terbitan (> 5 Tahun)

| No. | Seksi Sitasi | Jurnal / Sumber | Kategori Masalah | Hasil Verifikasi Internet |
| :---: | :--- | :--- | :--- | :--- |
| `[11]` | Intro | *Proc. ACM Hum.-Comput. Interact.* (`vol. 8, no. CSCW1`, 2024) | **Conference-track** + Tidak Relevan | Aktif Scopus (tipe *Journal*), namun merupakan *archival conference track* ACM CSCW 2024 (memuat "Proceedings" & kode `CSCW1`). **Wajib ganti.** |
| `[17]` | Intro, **`[Related Works]`** | *Eng. Technol. Appl. Sci. Res.* (ETASR, 2025) | **Scopus Discontinued** | Resmi **discontinued di Scopus sejak 7 Agu 2026** (cakupan berakhir di Vol. 16 No. 2, 2026). Berisiko tinggi pada skrining JEEEMI 2027 meski di *Related Works*. |
| `[18]` | Intro, **`[Related Works]`**, Results | *J. Inf. Eng. Educ. Technol.* (JIEET, 2025) | **Non-Scopus (SINTA 4)** | Jurnal nasional SINTA 4 (e-ISSN 2549-869X), bukan Scopus. Merupakan baseline langsung *MD-ViT* tim peneliti — putuskan apakah dipertahankan atau ditambah pembanding Scopus. |
| `[23]` | Intro | *(hilang di teks)* *Annu. Rev. Genom. Hum. Genet.* (2022) | **Book Series** + Relevan Lemah | Aktif Scopus Q1, tetapi bertipe **Book Series** (bukan regular *Journal*). Nama seri, volume, isu, dan halaman hilang total. |
| `[32]` | Intro | *Neurocomputing* (`vol. 429`, Mar 2021) | **> 5 Tahun (2021)** + Tidak Relevan | Usia 6 tahun pada 2027 (online Okt 2020) sekaligus salah atribusi dataset DemogPairs. **Wajib ganti.** |
| `[37]` | Methods | *IEEE Trans. Vis. Comput. Graph.* (`vol. 29, no. 6`, Jun 2023) | **Conference Special Section** | Jurnal Scopus Q1, namun `vol. 29, no. 6` adalah *Special Section on IEEE PacificVis 2023* (*journal-track* konferensi). Berisiko terkena aturan larangan konferensi. |
| `[40]` | Methods | *J. Comput. Commun.* (SCIRP, 2024) | **Non-Scopus** + Relevan Lemah | Tidak terindeks Scopus maupun ScimagoJR (ISSN 2327-5219). **Wajib ganti.** |
| `[54]` | Methods | *Expert Syst. Appl.* (`vol. 169`, May 2021) | **> 5 Tahun (2021)** | Aktif Scopus Q1 & relevan, tetapi terbitan 2021 (6 tahun di 2027). Disarankan ganti edisi 2022–2026. |
| `[74]` | Results & Disc. | *Sensors* (`vol. 21, no. 14`, Jul 2021) | **> 5 Tahun (2021)** | Aktif Scopus & relevan, tetapi terbitan 2021 (6 tahun di 2027). Disarankan ganti edisi 2022–2026. |
| `[76]` | Results & Disc. | *PLOS ONE* (`vol. 16, no. 8`, Aug 2021) | **> 5 Tahun (2021)** + Tidak Relevan | Terbitan 2021, bertentangan dengan klaim stabilitas statis, dan mengandung artefak Mendeley. **Wajib ganti.** |
| `[77]` | Results & Disc. | *Nature* (`vol. 589`, Jan 2021 / online Dec 2020) | **> 5 Tahun (2021)** + Tidak Relevan | Terbitan 2021 dan tidak membahas fusi emosi–usia. **Wajib ganti.** |

### Catatan Tambahan Status Sumber
- **Borderline usia:** `[1]` (*IEEE TBIOM*, DOI/online 2021, cetak Apr 2022) — masih aman jika mengacu tahun cetak 2022, namun perlu dicermati.
- **Jurnal diawasi namun terverifikasi AKTIF Scopus (2026):** `[2]` IJCDS, `[3]` IJIS (Wiley), `[5]`/`[57]` MTAP (Springer — aktif Scopus Q1 meski delisted dari WoS SCIE Okt 2024), `[15]` JoWUA (`[Related Works]`), `[16]` Information (`[Related Works]`), `[19]` ISI IIETA (`[Related Works]`), `[24]` JPRAS Open, `[27]` BDCC, `[29]` IET Signal Processing, `[66]`–`[70]` JRC UMY (aktif Scopus Q2/Q3, namun menumpuk 5 sitasi berurutan sisa draf JRC dan `[66]` ber-DOI mati).

---

## 2. Audit Relevansi Paragraf vs Isi Asli Paper

### 2.1. TIDAK RELEVAN — Wajib Ganti / Hapus (20 Referensi)

| No. | Seksi | Klaim di Paragraf Naskah | Isi Asli Paper (Terverifikasi) | Alasan Tidak Relevan |
| :---: | :--- | :--- | :--- | :--- |
| `[11]` | Intro | Pengenalan ras/gender mendukung personalisasi & keputusan di HRI | Cao et al. (2024) — *AI uncertainty* pada skrining kanker kulit (usia & literasi statistik) | Bukan pengenalan wajah ras/gender dan bukan domain HRI. |
| `[20]` | Intro & Methods | (1) Variasi ekspresi menggeser fitur demografis; (2) Sumber dataset **DemogPairs** | Yucer et al. (2024) — Survei bias rasial pada *face recognition* | (1) Fokus bias verifikasi identitas, bukan distorsi ekspresi; (2) **Salah atribusi DemogPairs** (aslinya Hupont & Fernández, 2019). |
| `[22]` | Intro | Ekspresi menggeser mata/alis/pipi/mulut sehingga ras/gender tidak konsisten | Fard et al. (2025/2026) — Dataset *AffectNet+* dengan *soft-labels* emosi majemuk | Fokus pembuatan label emosi, bukan pergeseran geometris atau inkonsistensi ras/gender. |
| `[25]` | Intro | Klasifikasi ras/gender berbasis multidomain feature fusion ViT | Yun (2025) — Klasifikasi desain visual buatan AI vs. manusia | Domain forensik media sama sekali tidak terkait wajah, ras/gender, maupun fusi multidomain. |
| `[27]` | Intro | Ekstraksi dengan pretrained **ViT-Emotion** (dinamis) & **ViT-Age** | Yaddaden (2025) — *Facial landmarks* + statistik video temporal + *ExtRa-Trees* | **Tidak memakai ViT/DL** dan salah tafsir "dinamis" (video temporal vs. citra statis). |
| `[32]` | Intro | Dataset **DemogPairs** yang seimbang untuk klasifikasi ras & gender | Wang & Deng (2021) — Survei umum *deep face recognition* | **Salah atribusi sumber DemogPairs** (seharusnya Hupont & Fernández, 2019) & inkonsisten dengan `[20]`. |
| `[48]` | Methods | Ekspresi emosi mengandung pola otot/mikro yang berkorelasi dengan demografi | Richoz et al. (2024) — Psikofisika persepsi manusia terhadap video ekspresi di bawah noise | Tidak membahas korelasi ekspresi–ras/gender; stimulus berupa video dinamis untuk pengamat manusia. |
| `[49]` | Methods | Pola perubahan mikro ekspresi berkorelasi dengan karakteristik demografis | Shao et al. (2025) — *Micro-Expression Recognition* dari urutan video temporal | Sama sekali tidak membahas atribut demografis (ras/gender) dan berbasis video. |
| `[52]` | Methods | Kombinasi domain emosi & usia lebih kaya dibanding domain tunggal/wajah umum | Hussain et al. (2025) — *EFFResNet-ViT* fusi arsitektur CNN+ViT untuk tumor otak | Fusi arsitektur pada citra medis, bukan fusi domain dinamis–statis wajah. |
| `[53]` | Methods | Sama dengan `[52]` (kombinasi dinamis–statis wajah via *concatenation*) | Ranipa et al. (2025) — Klasifikasi suara jantung (*phonocardiography*) dua-stream | Domain medis suara jantung; abstrak justru **mengkritik *concatenation*** karena *information loss* (**kontradiktif**). |
| `[57]` | Methods | Gabungan fitur emosi & usia lebih diskriminatif untuk ras & gender | Tang et al. (2023) — Fusi ekspresi wajah + suara (*speech*) untuk pengenalan **emosi** | Modalitas masukan (speech, tanpa usia) dan target tugas (emosi, bukan ras/gender) berbeda total. |
| `[63]` | Methods | Implementasi bawaan SVC menangani multi-kelas dengan strategi **OvO** | De Leone et al. (2025) — *Robust Twin Parametric Margin SVM* berbasis **OVA** | Bukan rujukan SVC OvO (LIBSVM/scikit-learn); metode utamanya justru memakai **OVA**. |
| `[64]` | Methods | Prediksi akhir OvO ditentukan mekanisme ***max-wins*** | Atik et al. (2023) — *SVM Chains* dengan ***Tournament Voting*** | Justru mengusulkan *tournament voting* sebagai pengganti *max-wins* standar. |
| `[69]` | Methods | Evaluasi menggunakan **5-fold cross-validation** | Abdualgalil et al. (2022, JRC) — Prediksi klinis DBD memakai **10-fold CV** | **Salah fakta** (paper memakai 10-fold, bukan 5-fold) + *citation padding* JRC domain klinis. |
| `[70]` | Methods | *Hyperparameter tuning* memakai **grid search** | Nguyen & Ha (2025, JRC) — Peramalan beban listrik memakai **Random–Bayesian HPO** | **Kontradiktif** (mengusulkan Random–Bayesian untuk menggantikan *grid search*) + *citation padding* JRC. |
| `[75]` | Discussion | Fitur **usia** menangkap morfologi stabil (struktur tulang & tekstur kulit) | Li et al. (2024) — Stereofotogrametri 3D perubahan kulit saat **ekspresi emosi** | Salah topik: membahas deformasi kulit dinamis akibat ekspresi, bukan usia/tulang stabil. |
| `[76]` | Discussion | Sama dengan `[75]` (morfologi usia statis/stabil) | Kurosumi et al. (2021) — Pengaruh **gerakan dinamis wajah** pada persepsi usia | **Berlawanan dengan klaim** (menekankan gerakan dinamis, bukan fitur statis, dan tanpa analisis tulang). |
| `[77]` | Discussion | Fusi emosi + usia mengintegrasikan *behavior* & *morphology* secara simultan | Cowen et al. (2021) — Universalitas 16 ekspresi wajah pada 6 juta video | Tidak membahas *feature fusion*, usia, morfologi, maupun klasifikasi ras/gender. |
| `[84]` | Discussion | **PCA tidak meningkatkan performa** karena menghilangkan informasi diskriminatif ViT | Elghandour (2025) — *PCA-NCA based ViT features* untuk sel darah putih | **Kontradiksi langsung:** paper justru memakai PCA-NCA untuk **meningkatkan** performa fitur ViT. |
| `[86]` | Discussion | *Feature fusion* domain komplementer meningkatkan klasifikasi **ras & gender** | Balachandran et al. (2025) — Pengenalan **emosi (FER)** lintas usia pada FER-2013 & CK+ | Tugas targetnya pengenalan emosi, bukan klasifikasi ras & gender dan bukan fusi 2 domain. |

### 2.2. RELEVAN LEMAH / KURANG TEPAT — Disarankan Ganti Bertahap (38 Referensi)

| Pola Kelemahan | Jumlah | Daftar Nomor & Ringkasan Temuan |
| :--- | :---: | :--- |
| **Klaim `ViT-Emotion`/`ViT-Age`/fusi ViT, namun paper aslinya CNN** | 4 | `[26]` (ResNet-50/100 + *OrdCon*), `[33]` (CNN + *hierarchical attention*), `[34]` (EfficientNet/MobileNetV3), `[35]` (CNN 2-cabang + Haar Cascade khusus emosi) |
| ***Citation padding* JRC (sisa migrasi draf JRC)** | 3 | `[66]` (daun bayam, Orange toolkit, DOI 404), `[67]` (CXR paru), `[68]` (EEG emosi) — seluruhnya dipakai untuk rumus metrik klasifikasi standar |
| **Domain sangat jauh untuk klaim ViT, fusi, SVM, & PCA** | 19 | `[31]` (tabular medis/sonar), `[36]` (pemalsuan citra), `[38]` (radiologi X-ray), `[39]` (ViT domain terkompresi), `[40]` (implementasi sekunder non-Scopus), `[45]` (VQA *remote sensing*), `[55]` (sensor mengemudi), `[56]` (bioinformatika), `[60]` (histopatologi kanker mulut), `[62]` (*quantum annealing* SVM *remote sensing*), `[71]` (UDA hiperspektral), `[72]` (fusi spasial–frekuensi *remote sensing*), `[78]` (forensik citra), `[79]` (varietas pisang ViT+SVM), `[80]` (SCViT *remote sensing*), `[81]` (radiomika medis), `[82]` (stres kekeringan kentang ViT+SVM), `[83]` (habitat bentik dasar laut), `[85]` (aritmia EKG *wearable*) |
| **Varian lanjutan, bukan rujukan fundamental ViT/SVM** | 4 | `[42]` (PLG-ViT paralel, bukan blok standar Transformer Encoder), `[58]` (KSVM ℓ₀-norm), `[59]` (*Regression-Based HPO* SVM), `[61]` (*Semi-Supervised SVM* / S3VM) |
| **Dukungan parsial / konteks sosial-klinis kurang pas dengan CV wajah** | 8 | `[10]` (kritik etika stereotip gender/usia robot lansia), `[13]` & `[14]` (personalisasi robot berbasis kognitif/kesehatan), `[21]` (pergeseran lokal FER tanpa ras/gender), `[23]` (GWAS genetika kraniofasial), `[24]` (bedah plastik resorpsi tulang), `[50]` (bedah afirmasi gender 100% Kaukasia tanpa usia/kulit/ras), `[51]` (CT penuaan tulang menunjukkan percepatan perubahan, tanpa kulit/ras) |

### 2.3. RELEVAN (28 Referensi)

`[1]`–`[9]`, `[12]`, `[15]`–`[19]`, `[28]`–`[30]`, `[37]`, `[41]`, `[43]`, `[44]`, `[46]`, `[47]`, `[54]`, `[65]`, `[73]`, `[74]`.

> [!TIP]
> Seluruh 5 pembanding utama di seksi *Related Works* (`[15]`–`[19]`) terverifikasi **akurat secara substansi** terhadap metode dan dataset masing-masing.

---

## 3. Audit Validitas DOI & Kelengkapan Metadata

| No. | Jenis Anomali | Detail Koreksi (vs. CrossRef & OJS Penerbit) |
| :---: | :--- | :--- |
| `[66]` | **DOI Mati (HTTP 404)** | `10.18196/jrc.v5i5.22546` 404 di CrossRef, OpenAlex, & `doi.org`. Artikel nyata terbit di OJS JRC (`Vol. 5 No. 5, pp. 1582–1598`), tetapi JRC tidak pernah menyetor DOI `v5i5` ke CrossRef. **Wajib hapus/ganti.** |
| `[9]` | **Nama jurnal + vol/no/art hilang** | Tambahkan *Journal of Intelligent & Robotic Systems*, `vol. 110, no. 2, Art. no. 45, 2024`. |
| `[23]` | **Nama seri + vol/no/pp hilang** | Aslinya *Annual Review of Genomics and Human Genetics*, `vol. 23, no. 1, pp. 383–412, 2022` *(Book Series)*. |
| `[70]` | **Urutan penulis terbalik** | Tertulis `C. K. Ha and T. A. Nguyen`; resmi CrossRef & OJS JRC adalah **`T. A. Nguyen and C. K. Ha`**. |
| `[22]` | **Early Access usang (2025)** | Sudah terbit resmi: `vol. 17, no. 1, pp. 784–800, Jan.–Mar. 2026`. |
| `[61]` | **Online First usang (2024)** | Sudah terbit resmi: `vol. 217, no. 1–2, pp. 79–121, May 2026`. |
| `[51]` | **Bulan terbit salah (`Nov. 2026`)** | Edisi resmi `vol. 46, no. 4` adalah **`Apr. 2026`**, `pp. 415–427` (tercampur bulan *Advance Access* Nov 2025). |
| `[20]` | **Tahun online vs cetak** | Tertulis `2024` (online Dec 2024); terbit cetak `vol. 57, no. 4` adalah **`Apr. 2025`**, `Art. no. 105, pp. 1–39`. |
| `[6]` | **Bulan online vs cetak + Art. no.** | Online `Dec. 2024`, print `2024`; tambahkan `Art. no. 25158414241302871`. |
| `[3]`, `[24]`, `[50]` | **Vol / isu / suplemen hilang** | `[3]` + `no. 1, Art. no. 7321175`; `[24]` + `vol. 48, pp. 828–845`; `[50]` + `no. S2, pp. S24–S30, Dec. 2022`. |
| `[83]` | **Duplikasi teks metadata** | `Remote Sensing 2026, Vol. 18, Page 1711, vol. 18, no. 11, p. 1711` → rapikan menjadi `Remote Sens., vol. 18, no. 11, Art. no. 1711, May 2026`. |
| `[41]`, `[76]` | **Artefak ekspor Mendeley** | `[41]` `Technologies (Basel).,` → `Technologies, vol. 13, no. 1, Art. no. 32`; `[76]` `no. 8 August` → `no. 8, Art. no. e0255570, Aug. 2021`. |
| `[16]`, `[34]`, `[55]`, `[64]` | **Tag `(Switzerland)` Scopus** | Hapus akhiran `(Switzerland)` pada nama jurnal MDPI; rapikan diakritik `[46]` (`A. Clapés`) & huruf kapital DOI (`[48]`, `[51]`, `[56]`, `[70]`, `[83]`). |
| **Global (82/86)** | **Halaman (`pp.`) / `Art. no.` hilang** | 82 dari 86 referensi belum mencantumkan `pp.` atau `Art. no.` (hanya `[19]`, `[25]`, `[70]`, `[83]` yang lengkap). Lengkapi di Mendeley sebelum submit JEEEMI. |

---

## 4. Prioritas Tindak Lanjut

> [!IMPORTANT]
> Target minimum JEEEMI adalah **≥ 50 referensi** jurnal Scopus aktif (≤ 5 tahun). Dengan mengganti Prioritas 1 dan sebagian Prioritas 2 memakai jurnal Scopus Q1/Q2 visi komputer & biometrika wajah (2022–2026), naskah tetap nyaman di atas ambang 50 referensi sekaligus jauh lebih kuat menghadapi *peer review*.

### Prioritas 1 — Wajib Ganti / Hapus (**28 referensi**: 26 non-RW + 2 RW)
- **26 non-*Related Works*:** `[11]`, `[20]`, `[22]`, `[23]`, `[25]`, `[27]`, `[32]`, `[37]`, `[40]`, `[48]`, `[49]`, `[52]`, `[53]`, `[54]`, `[57]`, `[63]`, `[64]`, `[66]`, `[69]`, `[70]`, `[74]`, `[75]`, `[76]`, `[77]`, `[84]`, `[86]` *(tidak relevan/kontradiktif, non-Scopus, conference-track, Book Series, DOI 404, atau > 5 tahun)*.
- **2 di *Related Works* (keputusan khusus):**
  - `[17]` (*ETASR*, *discontinued* Scopus Agu 2026) — **sangat disarankan ganti**.
  - `[18]` (*JIEET*, SINTA 4, baseline *MD-ViT* sendiri) — jika tetap dipertahankan sebagai pembanding langsung wajib, tambahkan pembanding tambahan dari jurnal Scopus aktif.
- **Perbaikan paling krusial:** koreksi atribusi **DemogPairs** (`[20]`, `[32]`), hapus seluruh **kontradiksi langsung** (`[53]`, `[63]`, `[64]`, `[69]`, `[70]`, `[75]`, `[76]`, `[84]`), dan ganti `[40]` serta `[66]`.

### Prioritas 2 — Ganti Bertahap (**35 referensi** Relevan Lemah di luar Prioritas 1)
- `[10]`, `[13]`, `[14]`, `[21]`, `[24]`, `[26]`, `[31]`, `[33]`–`[36]`, `[38]`, `[39]`, `[42]`, `[45]`, `[50]`, `[51]`, `[55]`, `[56]`, `[58]`–`[62]`, `[67]`, `[68]`, `[71]`, `[72]`, `[78]`–`[83]`, `[85]`.
- Utamakan mengganti paper lintas-domain ekstrem (pisang `[79]`, kentang `[82]`, bentik `[83]`, medis/JRC) dengan jurnal Scopus Q1/Q2 visi komputer & biometrika wajah (2022–2026).

### Bersih Secara Substansi & Sumber (**23 referensi**)
- `[1]`–`[9]`, `[12]`, `[15]`, `[16]`, `[19]`, `[28]`–`[30]`, `[41]`, `[43]`, `[44]`, `[46]`, `[47]`, `[65]`, `[73]`.
- Cukup lengkapi nomor halaman/`Art. no.` dan perbaiki metadata spesifik pada `[3]`, `[6]`, `[9]`, `[41]`.

---

## 5. Daftar Judul Referensi Bermasalah

Hanya memuat referensi yang perlu ditindaklanjuti agar mudah dicari dan diperbaiki/diganti langsung di Mendeley.

### 5.1. Prioritas 1 — Wajib Ganti / Hapus (28 Referensi)

| No. | Tahun | Judul Referensi | Masalah |
| :---: | :---: | :--- | :--- |
| `[11]` | 2024 | Designing for Appropriate Reliance: The Roles of AI Uncertainty Presentation, Initial User Decision, and User Demographics in AI-Assisted Decision-Making | Tidak relevan, Conference-track |
| `[17]` | 2025 | A Comparative Study of ResNet50 and YOLOv9 for Face Detection and Gender Classification | **RW**, Scopus discontinued |
| `[18]` | 2025 | MD-ViT: Multidomain Vision Transformer Fusion for Fair Demographic Attribute Recognition | **RW**, Non-Scopus |
| `[20]` | 2024 | Racial Bias within Face Recognition: A Survey | Tidak relevan, Perbaiki metadata |
| `[22]` | 2025 | AffectNet+: A Database for Enhancing Facial Expression Recognition With Soft-Labels | Tidak relevan, Perbaiki metadata |
| `[23]` | 2022 | Decoding the Human Face: Progress and Challenges in Understanding the Genetics of Craniofacial Morphology | Relevan lemah, Book Series, Perbaiki metadata |
| `[25]` | 2025 | Vision Transformers (ViTs) for Feature Extraction and Classification of AI-Generated Visual Designs | Tidak relevan |
| `[27]` | 2025 | Efficient Dynamic Emotion Recognition from Facial Expressions Using Statistical Spatio-Temporal Geometric Features | Tidak relevan |
| `[32]` | 2021 | Deep face recognition: A survey | Tidak relevan, >5 thn |
| `[37]` | 2023 | How Does Attention Work in Vision Transformers? A Visual Analytics Attempt | Conference-track |
| `[40]` | 2024 | Image Classification Based on Vision Transformer | Relevan lemah, Non-Scopus |
| `[48]` | 2024 | Recognizing facial expressions of emotion amid noise: A dynamic advantage | Tidak relevan |
| `[49]` | 2025 | Micro-Expression Recognition via Fine-Grained Dynamic Perception | Tidak relevan |
| `[52]` | 2025 | EFFResNet-ViT: A Fusion-Based Convolutional and Vision Transformer Model for Explainable Medical Image Classification | Tidak relevan |
| `[53]` | 2025 | Attention-Fusion-Based Two-Stream Vision Transformer for Heart Sound Classification | Tidak relevan |
| `[54]` | 2021 | Feature concatenation for adversarial domain adaptation | >5 thn |
| `[57]` | 2023 | Multimodal emotion recognition from facial expression and speech based on feature fusion | Tidak relevan |
| `[63]` | 2025 | A robust twin parametric margin support vector machine for multiclass classification | Tidak relevan |
| `[64]` | 2023 | Support Vector Machine Chains with a Novel Tournament Voting | Tidak relevan |
| `[66]` | 2024 | Integrated Deep Hybrid Learning Model Upon Spinach Leaf Classification and Prediction with Pristine Accuracy | Relevan lemah, DOI 404 |
| `[69]` | 2022 | Early Diagnosis for Dengue Disease Prediction Using Efficient Machine Learning Techniques Based on Clinical Data | Tidak relevan |
| `[70]` | 2025 | Long-Term Peak Load Forecasting with CNN Via Two-Stage Random–Bayesian Hyperparameter Optimization | Tidak relevan, Perbaiki metadata |
| `[74]` | 2021 | Changes in computer-analyzed facial expressions with age | >5 thn |
| `[75]` | 2024 | Estimating the Change in Facial Subunits During Positive and Negative Facial Expression Using Three-Dimensional Stereophotogrammetry Facial Analysis | Tidak relevan |
| `[76]` | 2021 | Does age-dynamic movement accelerate facial age impression? Perception of age from facial movement: Studies of Japanese women | Tidak relevan, >5 thn, Perbaiki metadata |
| `[77]` | 2021 | Sixteen facial expressions occur in similar contexts worldwide | Tidak relevan, >5 thn |
| `[84]` | 2025 | PCA-NCA based VIT features for classification of white blood cell images | Tidak relevan |
| `[86]` | 2025 | Facial expression-based emotion recognition across diverse age groups: a multi-scale vision transformer with contrastive learning approach | Tidak relevan |

### 5.2. Prioritas 2 — Relevan Lemah / Ganti Bertahap (35 Referensi)

| No. | Tahun | Judul Referensi | Masalah |
| :---: | :---: | :--- | :--- |
| `[10]` | 2022 | Gender and Age Stereotypes in Robotics for Eldercare: Ethical Implications of Stakeholder Perspectives from Technology Development, Industry, and Nursing | Relevan lemah |
| `[13]` | 2023 | A dichotomic approach to adaptive interaction for socially assistive robots | Relevan lemah |
| `[14]` | 2023 | Personalized home-care support for the elderly: a field experience with a social robot at home | Relevan lemah |
| `[21]` | 2025 | A Perception CNN for Facial Expression Recognition | Relevan lemah |
| `[24]` | 2026 | Facial Bone Aging: An Update and Literature Review | Relevan lemah, Perbaiki metadata |
| `[26]` | 2025 | From Age Estimation to Age-Invariant Face Recognition: Generalized Age Feature Extraction Using Order-Enhanced Contrastive Learning | Relevan lemah |
| `[31]` | 2025 | Optimizing high dimensional data classification with a hybrid AI driven feature selection framework and machine learning schema | Relevan lemah |
| `[33]` | 2024 | Hierarchical attention network with progressive feature fusion for facial expression recognition | Relevan lemah |
| `[34]` | 2024 | Facial Age Estimation Using Multi-Stage Deep Neural Networks | Relevan lemah |
| `[35]` | 2025 | A fine-grained human facial key feature extraction and fusion method for emotion recognition | Relevan lemah |
| `[36]` | 2025 | Lightweight End-to-End Patch-Based Self-Attention Network for Robust Image Forgery Detection | Relevan lemah |
| `[38]` | 2023 | Vision Transformer and Language Model Based Radiology Report Generation | Relevan lemah |
| `[39]` | 2024 | Compressed-Domain Vision Transformer for Image Classification | Relevan lemah |
| `[42]` | 2023 | PLG-ViT: Vision Transformer with Parallel Local and Global Self-Attention | Relevan lemah |
| `[45]` | 2022 | Bi-Modal Transformer-Based Approach for Visual Question Answering in Remote Sensing Imagery | Relevan lemah |
| `[50]` | 2022 | Sex Differences in Adult Facial Three-Dimensional Morphology: Application to Gender-Affirming Facial Surgery | Relevan lemah, Perbaiki metadata |
| `[51]` | 2026 | Twenty Years of Facial Skeletal Aging: Regional Rate Changes Through Longitudinal 3-Dimensional Computed Tomography Analysis | Relevan lemah, Perbaiki metadata |
| `[55]` | 2023 | Towards Sustainable Safe Driving: A Multimodal Fusion Method for Risk Level Recognition in Distracted Driving Status | Relevan lemah |
| `[56]` | 2022 | Multimodal deep learning for biomedical data fusion: a review | Relevan lemah |
| `[58]` | 2024 | Kernel support vector machine classifiers with ℓ0-norm hinge loss | Relevan lemah |
| `[59]` | 2024 | Regression-Based Hyperparameter Learning for Support Vector Machines | Relevan lemah |
| `[60]` | 2025 | Integrating support vector machines and deep learning features for oral cancer histopathology analysis | Relevan lemah |
| `[61]` | 2024 | Optimization meets machine learning: an exact algorithm for semi-supervised support vector machines | Relevan lemah, Perbaiki metadata |
| `[62]` | 2024 | A Single-Step Multiclass SVM Based on Quantum Annealing for Remote Sensing Data Classification | Relevan lemah |
| `[67]` | 2024 | Enhancing Pulmonary Disease Classification in Diseases: A Comparative Study of CNN and Optimized MobileNet Architectures | Relevan lemah |
| `[68]` | 2025 | Optimizing Gated Recurrent Unit Architecture for Enhanced EEG-Based Emotion Classification | Relevan lemah |
| `[71]` | 2022 | An Unsupervised Domain Adaptation Method Towards Multi-Level Features and Decision Boundaries for Cross-Scene Hyperspectral Image Classification | Relevan lemah |
| `[72]` | 2025 | Spatial–Frequency Multiple Feature Alignment for Cross-Domain Remote Sensing Scene Classification | Relevan lemah |
| `[78]` | 2025 | Hybrid framework for image forgery detection and robustness against adversarial attacks using vision transformer and SVM | Relevan lemah |
| `[79]` | 2025 | High precision banana variety identification using vision transformer based feature extraction and support vector machine | Relevan lemah |
| `[80]` | 2022 | SCViT: A Spatial-Channel Feature Preserving Vision Transformer for Remote Sensing Image Scene Classification | Relevan lemah |
| `[81]` | 2026 | An exploratory study on integrating radiomics with vision transformers for enhancing medical imaging classification accuracy | Relevan lemah |
| `[82]` | 2025 | An explainable vision transformer with transfer learning based efficient drought stress identification | Relevan lemah |
| `[83]` | 2026 | Integration of Superpixel Segmentation, Convolutional Neural Networks and Vision Transformers for Automatic Benthic Habitats Classification | Relevan lemah, Perbaiki metadata |
| `[85]` | 2025 | Generalizable Hybrid Wavelet–Deep Learning Architecture for Robust Arrhythmia Detection in Wearable ECG Monitoring | Relevan lemah |

### 5.3. Perbaikan Metadata Saja pada Referensi Bersih (4 Referensi)

| No. | Tahun | Judul Referensi | Masalah |
| :---: | :---: | :--- | :--- |
| `[3]` | 2024 | Learning Cognitive Features as Complementary for Facial Expression Recognition | Perbaiki metadata |
| `[6]` | 2024 | Facial artificial intelligence in ophthalmology and medicine: fundamental and transformative applications | Perbaiki metadata |
| `[9]` | 2024 | Emerging Frontiers in Human–Robot Interaction | Perbaiki metadata |
| `[41]` | 2025 | Vision Transformers for Image Classification: A Comparative Survey | Perbaiki metadata |
