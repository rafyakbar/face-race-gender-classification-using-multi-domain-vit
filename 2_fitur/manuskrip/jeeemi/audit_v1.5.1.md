# Audit Manuskrip `Draft EN - JEEEMI ... v1.5.1.docx`

- **Target:** `2_fitur/manuskrip/jeeemi/Draft EN - JEEEMI - Cross-Domain Feature Fusion of Emotion and Age Representations Using ViT for Race and Gender Classification - v1.5.1.docx` (13 halaman PDF)
- **Acuan:** `aturan_jeeemi.txt`, `template-JEEEMI2027.docx`, `AUTHOR_GUIDELINES` & `PUBLICATION_FEES` JEEEMI, 4 syarat *minimum desk rejection* Editor (Pak Tri), serta *ground truth* eksperimen `2_fitur` (`demogpairs_svm_vit-emotion-age_SVC.json`).
- **Status Kelayakan:** **BELUM LAYAK SUBMIT — RISIKO *DESK REJECTION* TINGGI** (gagal di 3 dari 4 syarat Pak Tri + syarat panjang minimum 10 halaman situs JEEEMI; seluruh angka eksperimen `92.08%` 100% terverifikasi akurat dan bebas kebocoran `3_fitur`).

---

## 1. Ringkasan Gerbang *Desk Rejection*

| No. | Kriteria Wajib | Kondisi `v1.5.1` | Status |
| :---: | :--- | :--- | :---: |
| 1 | **Persamaan & deskripsi ≥ 20** (Pak Tri #1) | Hanya **11** persamaan (`Eq. (1)–(11)`); kurang **9**; `Eq. (8)–(11)` salah rumus (*binary*, bukan 6-kelas) | **GAGAL** |
| 2 | **Gambar *high quality*** (Pak Tri #2) | `Fig. 1` 567 DPI (OK), tetapi `Fig. 2` (222 DPI), `Fig. 3` (212 DPI, masih ada `_`), & foto `Table 1` (165 DPI) **< 300 DPI** | **GAGAL** |
| 3 | ***Discussion* sesuai template ≥ 2 hal.** (Pak Tri #3) | Digabung di `IV. Results and Discussion` (`E. Discussion`), hanya **519 kata (~0,55 hal.)**, tanpa tabel pembanding & tanpa *Limitations* | **GAGAL** |
| 4 | **Referensi ≥ 50** (Pak Tri #4) | **58** ref (100% DOI hidup, Mendeley aktif), tetapi **55/58 hilang `pp.`/`Art. no.`**, **1 non-Scopus (`[16]`)**, **20 *off-domain*/salah metode** | **PARSIAL** |
| 5 | **Panjang *Abstract–Conclusion* ≥ 10 hal.** (Situs JEEEMI) | Hanya **~8,05 halaman** (hal. 1 s.d. 3 baris atas hal. 9); target optimal **tepat 10,0 hal.** (hindari denda +USD 50/hal. di atas 10 hal.) | **GAGAL** |
| 6 | **Integritas Visual & Batas 2 Objek/Hal.** | **Bug `C.` & `F.`** pada paragraf isi + loncatan baris `Table 5` (hal. 7–8); **Hal. 7 memuat 3 tabel** (`Table 4, 5, 6`) | **GAGAL** |

---

## 2. Persamaan (Min. 20), Matematika, & Metodologi

1. **Defisit & Kesalahan Rumus:** Tambah dari **11 → 22–26 persamaan** dan perbaiki:
   - `Eq. (8)–(11)`: ganti rumus biner menjadi akurasi 6-kelas $\frac{1}{N_{\text{test}}}\sum_{c=1}^{6}\text{TP}_c$ serta Macro-Precision, Macro-Recall, dan Macro-F1 ($\frac{1}{C}\sum_{c=1}^{C} \text{F1}_c$); tegakkan `TP/TN/FP/FN` (`<m:nor/>`).
   - `Eq. (3)` vs `Fig. 1`: samakan simbol konkatenasi (`∥` vs `⊕` di `Fig. 1` Kotak 4).
   - `Eq. (1)–(7)`: lengkapi dimensi ($Q,K,V,I$), ganti `R` → $\mathbb{R}$, definisikan variabel hilang ($x_i, x_j, x, \|\cdot\|_2, \gamma_{\text{scale}}, \gamma_{\text{auto}}$, `coef0 = 0`), hindari bentrok simbol `f(x)` vs `f_emo`, dan tambahkan formulasi multi-kelas **OvO (15 pasangan + *max-wins*)**.
2. **Format OMML:** Gunakan *display math* (`<m:oMathPara>`), hapus tag `w:lang="id-ID"` pada `Eq. (1), (5)–(11)`, dan ubah seluruh variabel matematika *inline* di paragraf dari Arial menjadi **OMML Cambria Math 10 pt**.
3. **Cetak Biru 22–26 Persamaan Asli (Tanpa *Padding*):**
   - *Preprocessing & Split* (2): normalisasi `ViTImageProcessor` ($\mu=\sigma=[0.5,0.5,0.5]$, bicubic); kendala *stratified split* 80:20.
   - *ViT-Base & Fusion* (8): *patch + `[CLS]` + positional embedding*; *LayerNorm*; *Scaled Dot-Product Attention*; *Multi-Head Self-Attention (MSA)*; *MLP + GELU*; blok *Pre-LN Encoder* ($\ell=1\dots 12$); ekstraksi `[CLS]` `ViT-Emotion` & `ViT-Age`; konkatenasi `1,536-D`.
   - *Pipeline & SVM* (9): *MinMaxScaler*; proyeksi *PCA* ($\tau \in \{0.50, 0.75\}$); dual *Soft-Margin SVM* ($0 \le \alpha_i \le C$); fungsi keputusan $g^{(p,q)}(\mathbf{x})$; aturan *voting* OvO; 3 kernel (Linear, Poly $r=0$, RBF); definisi $\gamma_{\text{scale}}$ & $\gamma_{\text{auto}}$.
   - *Evaluasi & Statistik* (7): 6-class Accuracy, Macro-Precision, Macro-Recall, Macro-F1, 5-Fold CV Mean ± SD, 95% Wilson CI, & *McNemar's Test*.
4. **Celah Metodologi (`AUTHOR_GUIDELINES` §6.7):**
   - Tambahkan sub-bab **`Statistical Analysis`** (saat ini 0 analisis statistik).
   - Tambahkan spesifikasi **hardware/software** (GPU/CPU, RAM, OS, versi Python/PyTorch/Transformers/scikit-learn/imblearn) dan waktu komputasi.
   - Jelaskan redundansi grid **288 kartesian → 168 unik** (120 duplikat `degree`/`gamma` pada Linear/RBF) dan tampilkan `n_components` (`0.5` vs `0.75`) di `Table 4`.
   - Ungkapkan secara transparan bahwa pemisahan 80:20 adalah ***image-level split*** (terdapat tumpang tindih subjek di DemogPairs: 600 subjek × 18 citra).

---

## 3. Kualitas Gambar (*High Quality*) & Tabel

1. **Resolusi & Visual Gambar:**
   - **`Fig. 1` (567 DPI):** OK, cukup ganti `⊕` → `∥` dan hapus duplikat `image20.png` (802 KB di `<mc:Fallback>`).
   - **`Fig. 2` (222 DPI — GAGAL):** Desain ulang lebih kompak (≥ 600 DPI/vektor), bungkus Text Box, dan perbaiki galat arsitektur Pre-LN/Post-LN (`LayerNorm → MHSA → Add → LayerNorm → MLP → Add`).
   - **`Fig. 3` (212 DPI — GAGAL):** Render ulang ≥ 600 DPI/vektor, hapus seluruh *underscore* (`Black_Males` → `Black Males`), urutkan kelas alfabetis, perbesar font label & angka, tambah *colorbar*.
   - **Foto `Table 1` (165 DPI — GAGAL):** Tingkatkan ke ≥ 300 DPI dan samakan rasio aspek `Asian Males` (`1,66 × 2,00 cm` → `2,00 × 2,00 cm`).
   - **Foto Penulis (Hal. 12):** Seragamkan ukuran foto Shukor (`2,00 × 2,36 cm`) agar sama dengan 4 penulis lain (`2,00 × 3,00 cm`).
2. **Aturan Tabel & Caption:**
   - Pecah penumpukan **3 tabel di Halaman 7** (`Table 4, 5, 6`) → maksimal **2 objek per halaman**.
   - Perbaiki caption `Table 4`: hanya **9 kata deskripsi** & memakai *Title Case* → ubah jadi ≥ 10 kata *Sentence case*.
   - Hapus **Bold** pada baris data `Table 2` (`Total`), `Table 5` (`Emotion + Age`), dan `Table 6` (`Ours`).
   - Seragamkan penulisan angka: `1,800`/`10,800` (`Table 2`), `True` (`Table 3`), `0.001` (`Table 4`), dan perbaiki pemotongan kata `F1-Score` di header `Table 6`.

---

## 4. Struktur Bab, *Discussion* (Min. 2 Hal.), *Conclusion*, & Target Halaman

1. **Restrukturisasi H1 sesuai `template-JEEEMI2027.docx`:**
   - Lebur `II. Related Works` ke dalam **`I. Introduction`**; tambahkan kalimat *Aim* eksplisit (*"Therefore, this study aims to..."*), rapikan tumpang tindih kontribusi #2 & #3, serta tambahkan paragraf ***Paper Structure*** yang saat ini hilang.
   - Ubah `III. Methods` → **`II. Materials and Methods`** (+ *Statistical Analysis*).
   - Pisahkan `IV. Results and Discussion` menjadi **`III. Results`** (tambah tabel metrik per-kelas + EOD) dan **`IV. Discussion`** mandiri (**≥ 2,0 halaman**).
2. **Isi Wajib `IV. Discussion` (4 Pilar Template, Tanpa Hasil Baru):**
   - *Deep Interpretation*: bedah taksonomi galat `Fig. 3` (**59,6%** ras saja, **33,3%** gender saja, **7,0%** keduanya; sel galat terbesar `Black_Females → White_Females = 16`), disparitas keadilan (**EOD = 6,39 pp**), dan uji signifikansi ablasi.
   - *Comparison Table*: tambahkan tabel perbandingan studi sejenis (format template: `Author(s), Year | Method | Limitations | Output`) dengan pembanding jurnal Scopus aktif (jangan hanya `MD-ViT [16]` SINTA 4).
   - *Limitations*: pindahkan dari Conclusion ke Discussion + tambahkan keterbatasan *image-level split*, *fairness gap* `6,39 pp`, dan biaya GridSearchCV / belum adanya uji latensi *edge*.
   - *Implications*: arahkan ke **Medical Informatics & Healthcare Engineering** (bukan sekadar *robot vision* JRC).
3. **`V. Conclusion`:** Padatkan dari 3 paragraf (387 kata) menjadi **1 paragraf tunggal** (~150–180 kata: *Aim + Findings dengan angka lengkap + Future Works*).
4. **Target Halaman Optimal:** Dari **~8,05 hal.** → **tepat ~10,0 halaman** (*Abstract–Conclusion*) agar lulus syarat minimum 10 halaman tanpa denda `+USD 50/halaman` di atas tarif APC `USD 385`.

---

## 5. Referensi (58 Entri) & Mendeley Cite

1. **Status Teknis:** 58 entri (≥ 50), 100% DOI aktif (HTTP 200), 100% *journal-article*, 0 ≤ 2021, dan **100% Mendeley Cite v3 aktif**.
2. **Sinkronisasi & Metadata Kritis:**
   - **55/58 (94,8%) hilang `pp.` / `Art. no.`** (hanya `[17], [28], [29]` yang lengkap) dan 50/58 tanpa bulan terbit.
   - **7 entri daftar pustaka belum tersinkron dengan JSON Mendeley** (`[3], [6], [19], [33], [40], [41], [47]`): `[41]` masih mencetak bulan salah **`Nov. 2026`** (seharusnya **`Apr. 2026`**), `[47]` masih *Online First* `2024` (seharusnya `vol. 217, no. 1–2, pp. 79–121, May 2026`), `[19]` hilang `vol. 48, pp. 828–845`.
   - Hapus tag negara `(Switzerland)`/`(Basel).` (`[15], [26], [33], [42]`), seragamkan singkatan jurnal IEEE, dan perbaiki diakritik (`[17], [38]`).
   - **Alur wajib:** *Refresh* Mendeley Cite **terlebih dahulu**, baru injeksi ulang *bookmark/hyperlink* `#Ref_X` di tahap akhir (karena *refresh* Mendeley menghapus link internal).
3. **Indeksasi & Relevansi Kritis:**
   - **1 Non-Scopus:** `[16]` (*JIEET*, SINTA 4, *self-citation* & satu-satunya *baseline* `Table 6`) → tambahkan ≥ 1–2 *baseline* Scopus di tabel perbandingan.
   - **20 Referensi Wajib Ganti:**
     - **15 *off-domain* / *forced padding*:** `[28]` (stroke JEEEMI *self-cite* untuk 5-fold CV), `[29]` (USG kantung empedu JEEEMI untuk GridSearchCV), `[30]` (*forgery* untuk `Eq. 1`), `[31]` (radiologi), `[42]` (mengemudi), `[46]` (kanker mulut), `[48]` (*quantum* *remote sensing*), `[50]–[51]` (sisa *padding* JRC paru/EEG), `[52]–[53], [56]` (*remote sensing*), `[55]` (*forgery*), `[57]` (radiomika), **`[58]`** (EKG *wearable* — **salah atribusi total** untuk PCA ViT!).
     - **5 salah metode (CNN disitasi untuk ViT/fusi):** `[20], [25], [26], [27]`, dan `[22]` di `P086`.
   - **Sitasi fondasional hilang:** **DemogPairs (Hupont & Fernández, *IEEE FG 2019*)** serta URL/*revision* checkpoint Hugging Face `dima806/*`.

---

## 6. Bug OOXML, Format Template, *Declarations*, & *Author Biography*

1. **Bug Kritis Halaman 7–8 (`C.`, `F.`, & Loncatan `Table 5`):** `<w:bookmarkStart w:name="_Ref226449588"/>` terselip di ujung heading bernomor `B. Ablation Study` (`BodyP 072`) sehingga setiap *cross-reference* `Table 5` menarik pindah baris dan huruf daftar `C.`/`F.` ke paragraf isi. Pindahkan ke awal paragraf `Table 5` (`BodyP 073`).
2. **3 Tautan Internal Bermasalah (`#Ref_1`, `#Eq_2`, `#Eq_3`):** `<w:bookmarkStart>` berada di luar `<w:p>` (langsung di `<w:body>`). Pindahkan masuk ke `<w:p>` target (juga rapikan `Ref_58` dan duplikat bookmark ID `2` & `_Ref226446619`).
3. **Format Template & Visual:**
   - **Judul:** Ganti `ViT` → `Vision Transformer` (`AUTHOR_GUIDELINES` §6.1: hindari singkatan di judul).
   - **Kotak Abstract:** Tambahkan `<w:shd w:fill="DEEAF6"/>` pada `<w:tcPr>` (saat ini tercetak putih polos).
   - **Footer:** Kembalikan tanggal sesuai `template-JEEEMI2027.docx` (tidak boleh diubah).
   - **Hal. 5 (`P048`):** Pecah peregangan spasi parah (*white rivers*) akibat nama model `dima806/...` yang panjang.
   - **Hal. 12–13:** Tambah `Enter 1` sebelum `AUTHOR BIOGRAPHY`; perpanjang bio **Rezky (97 kata)** & **Yuni (97 kata)** menjadi ≥ 105 kata (syarat min. 100 kata); rapikan *orphan* 8 baris di Hal. 13; ubah spasi ref `1,8 pt` → `2,4 pt`; bersihkan **358 run** ber-tag `w:lang="id-ID"`.
   - **Afiliasi Shukor:** Konfirmasi pemakaian nama lama (*Faculty of Computer and Mathematical Sciences*) vs nama baru UiTM di `prompts.txt`.
4. **Perbaikan *Declarations* (`AUTHOR_GUIDELINES` §7):**
   - **Generative AI (KRITIS):** Ganti **`"Gemini Neon"`** (nama internal) dengan nama produk publik (mis. *Google Gemini*).
   - **Funding:** Tambahkan nomor hibah/kontrak BIMA & nama kementerian.
   - **Competing Interests:** Gunakan kalimat baku §7.8 (*"The authors declare that they have no competing interests."*).
   - **Author Contributions:** Gunakan format peran CRediT + tambahkan kalimat penutup akuntabilitas wajib template.

---

## 7. Data Statistik Terverifikasi `2_fitur` (Siap Dimasukkan ke `v1.6`)

| Metrik / Uji | Nilai Terverifikasi (`results_old` `2_fitur`, $N = 2{,}160$) |
| :--- | :--- |
| **Test Accuracy & 95% Wilson CI** | `92.08%` (`1,989/2,160`), 95% CI **`[90.87%, 93.15%]`** (Emotion: `[88.86%, 91.37%]`; Age: `[86.18%, 88.96%]`) |
| **5-Fold CV (Best Config)** | **`90.17% ± 0.65%`** (`[90.97, 90.62, 89.41, 90.22, 89.64]`) |
| **McNemar's Test (vs Emotion)** | $b=89, c=48$, $\chi^2_{\text{cc}} = 11.68$, **$p = 5.81 \times 10^{-4}$** ($p < 0.001$) |
| **McNemar's Test (vs Age)** | $b=143, c=47$, $\chi^2_{\text{cc}} = 47.50$, **$p = 1.83 \times 10^{-12}$** ($p < 0.001$) |
| **Recall Per-Kelas & EOD** | Tertinggi `Black Males` **94.72%** (`341/360`) & `White Males` **94.44%** (`340/360`); terendah `Black Females` **88.33%** (`318/360`) → **EOD = 6.39 pp** |
| **Taksonomi Galat (`171` error)** | `102` ras saja (**59.6%**), `57` gender saja (**33.3%**), `12` ras + gender (**7.0%**); sel galat terbesar `Black_Females → White_Females` (`16`) |

---

## 8. Bahasa Inggris, *Aims & Scope*, & Berkas Submit Wajib

1. **Reposisi *Aims & Scope* JEEEMI:** Kurangi *framing* JRC (*service/social robot vision*) di Abstract, Intro, dan Keywords; tonjolkan relevansi **Medical Informatics & Healthcare Assistive Engineering** (audit keadilan AI wajah medis, stratifikasi klinis/telemedisin, robotika asistif kesehatan lansia).
2. **Poles Bahasa & Konsistensi:**
   - Kurangi *translationese*: `able to` (`21×`, hapus pleonasme `able to improve its ability` di `P086`), `produce` (`29×`), `the X process` (`8×`), `in the form of`, `more optimally` (`P050`), `age representations that represent` (`P017`), `face photos` → `facial images`, `proven by` → `demonstrated by`, dan gabungkan 4 kalimat metrik kaku di Abstract.
   - Seragamkan: `multi-domain` / `cross-domain`, `1,536-D`, `5-fold cross-validation`, `preprocessing`, `F1-score`.
3. **4 Berkas Pendamping Portal JEEEMI (Belum Tersedia):**
   - **Cover Letter** (§4.2)
   - **Statement of Originality** bertanda tangan (§4.3)
   - **Graphical Abstract** (§4.4)
   - **Cover Image** (`660 × 295 px`, Landscape, ≥ 300 DPI, JPG/PNG)

---

## 9. Urutan Eksekusi Revisi Disarankan (`v1.6`)

1. **Tahap 1 (Referensi di Mendeley):** Ganti 20 referensi *off-domain*/CNN, lengkapi `pp.`/`Art. no.` (55 entri), tambah sitasi DemogPairs & pembanding Scopus, lalu **Refresh Mendeley Cite**.
2. **Tahap 2 (Struktur, Persamaan, & Konten):** Restrukturisasi H1 (`I`–`V`), perluas persamaan jadi **22–26** (+ *Statistical Analysis* & hardware/software), bangun `IV. Discussion` **≥ 2 halaman**, padatkan `V. Conclusion` jadi 1 paragraf, dan selaraskan *framing* Medical Informatics hingga **Abstract–Conclusion tepat ~10,0 halaman**.
3. **Tahap 3 (Gambar & Visual):** Render ulang `Fig. 2`, `Fig. 3`, dan `Table 1` ≥ 600/300 DPI, samakan simbol `∥` di `Fig. 1`, seragamkan foto penulis, dan pecah penumpukan 3 tabel di Hal. 7.
4. **Tahap 4 (OOXML, *Declarations*, & Bahasa):** Perbaiki bookmark `_Ref226449588`, `Ref_1`, `Eq_2`, `Eq_3` (paling akhir setelah Mendeley *refresh*), perbaiki shading `#DEEAF6` Abstract, hapus `id-ID`, revisi bio Rezky & Yuni ≥ 105 kata, ganti `"Gemini Neon"` & lengkapi *Declarations*, poles *translationese*.
5. **Tahap 5 (Paket Submit):** Siapkan *Cover Letter*, *Statement of Originality*, *Graphical Abstract*, dan *Cover Image* (`660 × 295 px`, 300 DPI), lalu verifikasi render PDF akhir di MS Word.
