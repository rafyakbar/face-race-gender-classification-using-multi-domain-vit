# Revisi — Hasil Scan Gambar di Folder `revisi/`

Transkripsi dari **5 gambar** yang dibaca berurutan. Chip overlay antarmuka screenshot (`Multi-Domain_Vision_Tran...`) tidak dituliskan karena bukan bagian isi dokumen.

**Sumber:**

1. `WhatsApp Image 2026-12-05 at 17.09.06.jpeg`
2. `WhatsApp Image 2026-12-05 at 17.09.07.jpeg`
3. `WhatsApp Image 2026-12-05 at 17.09.08.jpeg`
4. `WhatsApp Image 2026-12-05 at 17.09.09.jpeg`
5. `WhatsApp Image 2026-12-05 at 17.09.10.jpeg`

---

## Gambar 1 — `17.09.06.jpeg`

- **Klaim Latensi Inferensi “0,0046 ms” Berisiko Dinilai Menyesatkan:** Di Abstrak, Bagian IV-A, dan Kesimpulan, model LR ditonjolkan memiliki latensi `0,0046 ms/sampel` dan ukuran `0,11 MB` sehingga disebut *ultra-lightweight* untuk *practical deployment*. Reviewer yang kritis akan segera mempertanyakan: pada skenario *deployment* nyata untuk gambar baru, sistem tetap wajib menjalankan **tiga *backbone* ViT-Base (~258 juta parameter)** dengan **waktu ekstraksi 124,50 ms/gambar di RTX 4060** sebelum LR bekerja.
  - **Solusi:** Sajikan angka secara berpasangan di Bagian IV-A dan Kesimpulan: bedakan dengan tegas antara *end-to-end online inference latency* (~124,50 ms/gambar, didominasi ekstraksi 3 ViT) dan *marginal downstream classification overhead* (0,0046 ms/sampel pada *embedding* yang sudah diekstrak/tersimpan).

- **Perbandingan Waktu Pelatihan CV yang Kurang Setara (LR vs. SVM):** Naskah mengklaim pelatihan 5-fold CV LR (`54,78 menit`) adalah `9,3×` lebih cepat daripada SVM (`511,10 menit`). Padahal, ruang pencarian LR hanya berisi **96 kombinasi (480 fit)**, sedangkan SVM mengevaluasi **288 kombinasi Kartesian (1.440 fit)** — yang mana **120 kombinasi di antaranya (600 fit) redundan** karena parameter `degree` tidak dipakai oleh kernel `linear`/`rbf` dan `gamma` tidak dipakai oleh `linear`.
  - **Solusi:** Laporkan pula **rata-rata waktu per *fit*** (LR: ~6,85 detik/fit vs. SVM: ~21,30 detik/fit, tetap **3,1× lebih cepat**) atau waktu *final refit* pada hiperparameter terbaik di Tabel 12, serta tambahkan catatan kaki pada Tabel 6 mengenai **168 konfigurasi unik efektif** tersebut.

---

## Gambar 2 — `17.09.07.jpeg`

- **Potensi *Upstream Pre-training Overlap* (VGGFace2 vs. DemogPairs):** *Backbone* `ViT-Face` (`skutaada/VIT-VGGFace`) dilatih pada VGGFace2, padahal dataset DemogPairs sendiri disusun sebagian dari gambar-gambar VGGFace2. Meskipun partisi *downstream* Anda sudah 0% *subject-disjoint*, *reviewer* bidang biometrika sering menyoroti kebocoran hulu (*upstream overlap*) ini.
  - **Solusi:** Tambahkan satu kalimat transparan di bagian keterbatasan (Bagian V) yang mengakui kemungkinan irisan identitas pada tahap *pre-training* publik (`VGGFace2`), sehingga semakin memperkuat urgensi validasi lintas-dataset (*FairFace*/*UTKFace*) pada riset lanjutan.

## 2. Temuan Kritis pada Persamaan Matematika & Konsistensi Data

- **Kesalahan Rumus Persamaan (22) — WAJIB DIPERBAIKI:** Pada penyebut rumus *Wilson Score 95% Confidence Interval*, tertulis $1 + \frac{\hat{p}^2}{N}$. Rumus yang benar seharusnya menggunakan $z^2$, yaitu:

$$
CI_{95\%} = \frac{\hat{p} + \frac{z^2}{2N} \pm z \sqrt{\frac{\hat{p}(1-\hat{p})}{N} + \frac{z^2}{4N^2}}}{1 + \frac{z^2}{N}}
$$

  > (Nilai numerik CI pada Tabel 7–10 seperti `[87.25, 89.93]` sudah dihitung menggunakan rumus yang benar, sehingga kesalahannya murni pada penulisan LaTeX/persamaan.)

- **Tanda Nilai Mutlak pada Persamaan (21) dan (23):** Pastikan tanda nilai mutlak muncul tercetak dengan jelas pada uji McNemar terkoreksi Edwards $\chi^2 = \frac{(|b-c|-1)^2}{b+c}$ dan EOD $\max_{i,j} |\mathrm{Recall}_i - \mathrm{Recall}_j|$.

---

## Gambar 3 — `17.09.08.jpeg`

## 3. Audit Kesesuaian *Response Letter* vs. Manuskrip

Terdapat banyak ketidaksinkronan nomor halaman antara rujukan di *Response Letter* dan posisi aktual pada PDF bersih (*Clean Manuscript*). Bagi *reviewer*, salah merujuk halaman menimbulkan kesan kurang teliti. Berikut daftar ketidaksesuaian yang terdeteksi:

| Rujukan di *Response Letter* | Klaim di *Response Letter* | Lokasi Aktual di PDF |
| --- | --- | --- |
| **Section II (Related Works)** (R1#2, R2#1) | Pages 2–4 / Subsection II-C<br>Pages 3–4 | Halaman 2–3 (II-C selesai di Hal. 3) |
| **Figure 1** (R2#2) | Page 5 | Halaman 4 |
| **Table 1** (R1#5, R2#2) | Page 6 | Halaman 5 |
| **Figure 3** (R1#3) | Page 6 | Halaman 5 |
| **Section III-B & Eq. (5)–(8)** (R1#3, R2#3) | Pages 4–5 / Para 2 Page 4 | Halaman 4–6 (Para 2 di Hal. 5; Eq. 7–8 di Hal. 6) |
| **Section IV-A Para 6** (R1#5) | Pages 9 and 11 | Halaman 10 |
| **Table 11 & Table 12** (R1#5) | Table 11 (Page 10), Table 12 (Page 12) | Keduanya di Halaman 11 |
| **Section IV-B & Table 13** (R2#2) | Pages 11–12 | Section IV-B di Hal. 10–11; Table 13 di Hal. 11 |
| **Figure 4 & Section IV-D** (R1#4) | Fig. 4 (Page 12), Sec. IV-D (Pages 11 and 13) | Fig. 4 di Hal. 13; Sec. IV-D di Hal. 12 |
| **Section V (Conclusion)** (R1#7) | Page 14 | Halaman 13–14 |

---

## Gambar 4 — `17.09.09.jpeg`

> **Rekomendasi:** Cantumkan catatan di awal *Response Letter* bahwa seluruh nomor halaman merujuk pada *Clean Updated Manuscript* (atau *Highlighted PDF*), lalu sinkronkan ulang seluruh nomor halaman tepat setelah kompilasi PDF final selesai.

## 4. Perbaikan Teknis, Visual, & Format IEEE Access

Berikut daftar perbaikan teknis (*minor errors*) yang perlu dibersihkan sebelum unggah ulang:

- **Posisi *Caption* Tabel 8, 9, dan 10:** Pastikan judul (*caption*) Tabel 8, Tabel 9, dan Tabel 10 diletakkan **di atas tabel** sesuai standar IEEE Access (pada struktur PDF saat ini, posisi teks *caption* ketiga tabel tersebut terbaca di bawah tabel, berbeda dengan Tabel 1–7 dan 11–16).

- **Footer Template & Afiliasi Penulis:**
  - Perbarui *footer* di setiap halaman dari `VOLUME 11, 2023` menjadi `VOLUME 14, 2026` (atau *placeholder* tahun 2026 sesuai DOI `10.1109/ACCESS.2026.0000000`).
  - Periksa kembali angka superskrip afiliasi `1` pada nama penulis pertama (`RICKY EKA PUTRA`) dan pada baris afiliasi `Department of Informatics`.

---

## Gambar 5 — `17.09.10.jpeg`

- **Gaya Bahasa Biografi Penulis (Hal. 15–16):** Frasa *“three pillars of higher education”* dan *“three-pillar academic activities”* merupakan terjemahan harfiah dari *Tridharma Perguruan Tinggi* yang kurang lazim bagi pembaca internasional; ubah menjadi frasa akademik internasional standar seperti *“teaching, research, and community outreach”*.

## 5. Urutan Prioritas Eksekusi Sebelum Submit Ulang

1. **Prioritas Wajib (Cegah *Reject* Teknis & Ilmiah):** Perbaiki rumus Eq. (22), tambahkan minimal 2–3 *baseline* eksternal pada protokol *Subject-Disjoint* di Tabel 16 (termasuk *generic* ViT-Base & XGBoost), luruskan klaim latensi *end-to-end* vs. *downstream head*, normalisasi narasi waktu CV per-*fit*, dan sinkronkan 100% nomor halaman di *Response Letter*.
2. **Prioritas Tinggi (Tingkatkan Kesan Profesionalitas):** Hilangkan duplikasi Eq. (2)/(5) dan (4)/(8), tambahkan angka `593/600 (98,83%)` ke Bagian IV-B, tambahkan *caveat* irisan *upstream* VGGFace2 di Bagian V, serta rapikan seluruh *typo* tabel, *caption*, *footer*, dan kejelasan Gambar 3 & 4.

> Apakah Anda ingin mengunggah atau menempelkan sisa *Response Letter* untuk **Reviewer #2 (Concern #3 sampai akhir)** agar saya dapat mengaudit kelengkapan jawaban Anda terhadap seluruh komentar Reviewer #2 secara tuntas?
