# Session Log (Lanjutan) — 2026-12-13

**Workspace:** `D:\Rafy\Research\face-race-gender-classification-using-multi-domain-vit`  
**Fokus Sesi:** Finalisasi bukti **SS-10** menjadi 6 gambar terpisah, pembuatan **video profil hasil penelitian** dengan demo Gradio 6 percobaan, audit data held-out, eksperimen singkat bang-motion, dan penambahan backsound dari FreeToUse.

> Catatan: file `session_2026-12-13.md` berisi catatan awal hari ini (logbook & SS-01 s.d. SS-10 versi satu gambar). File ini mendokumentasikan pekerjaan lanjutan setelahnya.

---

## 1. Finalisasi SS-10 — 6 Gambar Terpisah

Permintaan pengguna: SS-10 harus berisi **beberapa gambar**, bukan satu komposit, dan akhirnya **6 gambar terpisah**.

Perubahan:
- `2_fitur/logbook/ss/SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.py` ditulis ulang:
  - Memilih **6 citra held-out test**, satu per kelas DemogPairs, dari split stratified 80:20 `random_state=42` yang sama dengan pelatihan SVM (fungsi `select_test_samples`).
  - Menyimpan satu PNG per percobaan: `SS-10_Percobaan_1_Asian_Females.png` … `SS-10_Percobaan_6_White_Males.png`.
  - Menulis manifest `SS-10_Percobaan_hasil.json` (aktual, prediksi, confidence, nama file).
  - Komposit `SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png` tetap dibuat, hanya dipakai sebagai thumbnail/indeks di tabel logbook.
  - Sinkronisasi upload ditambahkan: menunggu `src` pratinjau Gradio berubah, validasi terhadap `interface.fn`, dan retry hingga 3× (mengatasi race yang sebelumnya membuat prediksi tertinggal satu langkah).
- `generate_logbook_docx_pdf.py` diubah: SS-10 dirender sebagai 6 figure terpisah, masing-masing dengan caption `Percobaan n | Aktual | Prediksi (confidence) [BENAR/SALAH]`, pada DOCX A4 portrait 2 halaman → PDF via Word COM.
- Seluruh 10 pasangan SS DOCX/PDF dan `Logbook Rezky 2 Fitur.docx` dibangun ulang.

Hasil akhir 6/6 benar:

| # | Aktual | Prediksi | Keyakinan |
|---|---|---|---|
| 1 | Asian_Females | Asian_Females | 100% |
| 2 | Asian_Males | Asian_Males | 97% |
| 3 | Black_Females | Black_Females | 100% |
| 4 | Black_Males | Black_Males | 100% |
| 5 | White_Females | White_Females | 82% |
| 6 | White_Males | White_Males | 100% |

Catatan lingkungan: skrip SS-10 dijalankan dengan venv
`C:\Users\fidel\.gemini\antigravity-cli\brain\49154c6c-7e6c-40dc-9d03-f9bfb4c0bcd0\scratch\venv_gradio\Scripts\python.exe` (gradio 6.33, torch CPU, playwright) karena `python` bawaan tidak punya dependensi tersebut. Word COM dipanggil lewat subprocess PowerShell.

---

## 2. Video Profil Hasil Penelitian (versi ffmpeg — final)

Folder: `2_fitur/video_profil/`

Skrip:
- `record_gradio_demo.py` — merekam interaksi Gradio asli memakai Playwright `record_video_dir` (1280×720); **bukan** ego-browser. Awalnya 3 percobaan, lalu diperbaiki menjadi **6 percobaan** sesuai permintaan.
- `build_profile_video.py` — menyusun slide (Pillow) + klip rekaman dengan `ffmpeg`, menghasilkan MP4.
- Hasil: `Video Profil Hasil Penelitian 2 Fitur.mp4` — **68,03 dtk, 1280×720, 30 fps**, tanpa suara (semula sesuai pilihan "teks saja").
- Klip mentah: `assets/gradio_demo_raw.webm` (34,5 dtk).

Isi video: judul & tim peneliti (dari poster asli), latar belakang, metode fusi ViT-Emotion + ViT-Age (768-D + 768-D → 1.536-D) + SVM RBF, hasil (akurasi uji 92,08%, presisi 92,10%, recall 92,08%, F1 92,09%, +3,01 poin atas MD-ViT 89,07%), demo 6 prediksi, penutup.

---

## 3. Audit Data Held-Out (Python)

Dua skrip audit dibuat dan dijalankan dengan venv yang sama:

- `verify_test_samples.py` — mereproduksi split 80:20 `random_state=42`, menghasilkan `assets/test_split_verification.txt`.
- `audit_demo_data.py` — audit 3 lapis: integritas split, keanggotaan 6 citra demo, serta pemeriksaan statis bahwa skrip rekaman memakai `select_test_samples(mod)` dan SVM dilatih hanya pada `X_train`.

Semua pemeriksaan **PASS**:

| Kelas | File | Index | Split |
|---|---|---|---|
| Asian_Females | able_wanamakok/025.jpg | 11 | TEST |
| Asian_Males | 14th_dalai_lama/0047_01.jpg | 1802 | TEST |
| Black_Females | aisha_tyler/006.jpg | 3600 | TEST |
| Black_Males | 50_cent/020.jpg | 5401 | TEST |
| White_Females | abigail_spencer/014.jpg | 7201 | TEST |
| White_Males | amir_arison/008.jpg | 9003 | TEST |

- Total 10.800 = 8.640 latih + 2.160 uji; irisan 0; gabungan = semua data.
- Model cache `clf_demogpairs_svm_vit-emotion-age_SVC.pkl` terbaca, `n_support = 5.263` (≤ 8.640 data latih).
- Kesimpulan: demo Gradio memakai 6 citra data uji; model tidak pernah melihatnya saat latih → prediksi membuktikan generalisasi, bukan hafalan.

Istilah **held-out** dijelaskan kepada pengguna: citra yang sengaja disisihkan dari pelatihan dan hanya dipakai untuk pengujian, analog dengan soal ujian yang berbeda dari soal latihan.

---

## 4. Eksperimen bang-motion (dibatalkan)

- Pengguna menanyakan gaya yang cocok dari `bangtutorial/bang-motion`; rekomendasi: **Aksi kontinu** untuk metode/hasil, **Grainy gradient** untuk pembuka, dan **Product tour with claims** untuk demo Gradio.
- Skill dipasang global ke 6 lokasi: `~\.config\opencode\skills`, `~\.agents\skills`, `~\.claude\skills`, `~\.codex\skills`, `~\.gemini\config\skills`, `~\.gemini\antigravity-cli\skills` (versi 1.19.0). Plugin Claude Code tidak dipasang agar tidak bentrok.
- Versi `index.html` dibangun (starter explainer aksi kontinu), diverifikasi 14 frame kunci via Playwright, dan diexport frame-demi-frame ke MP4 (69 dtk, 1280×720, 24 fps, 23 MB).
- **Pengguna membatalkan**: "tidak usah menggunakan bang motion, seperti video yg tadi saja". Folder `bang_motion/` dihapus; skill tetap terpasang global.

---

## 5. Backsound dari FreeToUse (ego-browser)

Permintaan: cari musik di https://freetouse.com/music memakai **ego-browser**, unduh, lalu edit ulang video.

Langkah:
1. Skill `ego-browser` dimuat; `ego-browser skill` dijalankan (guide v2.2.1). Task space `3` dibuat.
2. Pencarian "ambient" → 172 trek. Dipilih **"Information Flow" by Aylex** (Ambient / Technology / Downtempo, 2:40).
3. Tombol Download tidak menghasilkan event unduhan. Endpoint di dalam JS ditemukan dengan memantau `HTMLAnchorElement.prototype.click`:
   `https://freetouse.com/music/download/Aylex/Information%20Flow?format=mp3` (URL versi lowercase menghasilkan 404).
4. Diunduh lewat `page.fetch(..., { saveAs })` → `assets/information_flow_aylex.mp3` (6,13 MB, 320 kbps).
5. Lisensi dicek: **Free To Use License** — boleh untuk konten non-komersial; komersial/monetisasi butuh atribusi atau lisensi berbayar. Atribusi dicatat di `CREDITS.md`.
6. Audio diproses ffmpeg: dipotong 68,03 dtk, volume 0,55, fade in 1,5 dtk, fade out 3 dtk, AAC stereo 44,1 kHz 192 kbps (mean −17,4 dB). Video stream disalin tanpa re-encode.
7. File `Video Profil Hasil Penelitian 2 Fitur (dengan backsound).mp4` ditimpa dengan versi FreeToUse. Versi tanpa musik tetap dipertahankan. Backsound sintetis lama (`assets/backsound_ambient.wav`) tidak dipakai lagi.
8. Task space ego-browser ditutup dengan `finish({ keep: [] })`.

---

## 6. Status Akhir & File Kunci

| File | Keterangan |
|---|---|
| `2_fitur/logbook/ss/SS-10_Percobaan_hasil.json` | Manifest 6 percobaan |
| `2_fitur/logbook/ss/SS-10_Percobaan_1..6_*.png` | 6 bukti gambar terpisah |
| `2_fitur/logbook/ss/SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.docx/.pdf` | Dokumen SS-10, 6 gambar, A4 portrait 2 halaman |
| `2_fitur/logbook/Logbook Rezky 2 Fitur.docx` | Logbook Word terbaru |
| `2_fitur/video_profil/Video Profil Hasil Penelitian 2 Fitur.mp4` | Video tanpa suara (68 dtk) |
| `2_fitur/video_profil/Video Profil Hasil Penelitian 2 Fitur (dengan backsound).mp4` | **Video final** dengan musik FreeToUse |
| `2_fitur/video_profil/assets/information_flow_aylex.mp3` | Musik unduhan |
| `2_fitur/video_profil/CREDITS.md` | Atribusi & ketentuan lisensi |
| `2_fitur/video_profil/verify_test_samples.py`, `audit_demo_data.py` | Audit held-out |
| `2_fitur/video_profil/record_gradio_demo.py`, `build_profile_video.py`, `add_music.py` | Skrip produksi |

Tidak ada commit/push yang dilakukan dalam sesi lanjutan ini.
