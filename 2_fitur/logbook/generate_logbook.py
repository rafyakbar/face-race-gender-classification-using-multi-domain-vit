"""Generate the BIMA 2026 research logbook Excel workbook for the 2-feature track."""

from io import BytesIO
from pathlib import Path
from PIL import Image as PILImage
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, OneCellAnchor
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.utils.units import pixels_to_EMU


OUT_DIR = Path(__file__).resolve().parent
OUT_XLSX = OUT_DIR / "Logbook Rezky 2 Fitur.xlsx"

THIN_SIDE = Side(style="thin", color="D0D7DE")
CELL_BORDER = Border(left=THIN_SIDE, right=THIN_SIDE, top=THIN_SIDE, bottom=THIN_SIDE)

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")

TITLE_FONT = Font(name="Calibri", size=13, bold=True, color="1F4E78")
SUBTITLE_FONT = Font(name="Calibri", size=10, italic=True, color="4B5563")

EXISTING_FILL = PatternFill("solid", fgColor="E2EFDA")
ALT_FILL = PatternFill("solid", fgColor="F8FAFC")
WHITE_FILL = PatternFill("solid", fgColor="FFFFFF")
GANTT_FILL = PatternFill("solid", fgColor="BDD7EE")
WARN_FILL = PatternFill("solid", fgColor="FFF2CC")

BODY_FONT = Font(name="Calibri", size=10, color="111827")
BOLD_FONT = Font(name="Calibri", size=10, bold=True, color="111827")


LOGBOOK_ROWS = [
    {
        "tanggal": "05/05/2026",
        "bulan": "Bulan 5 (Mei)",
        "tahapan": "1. Studi Literatur dan Pengolahan Data",
        "uraian": "Studi literatur arsitektur Vision Transformer (ViT), fusi fitur lintas domain, dan analisis bias demografis ras serta gender.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-01_Studi_Literatur_Referensi_Scopus.png",
        "kebutuhan_ss": "SS folder daftar PDF literatur terkait (related_works) — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-01_Studi_Literatur_Referensi_Scopus.png",
    },
    {
        "tanggal": "06/05/2026",
        "bulan": "Bulan 5 (Mei)",
        "tahapan": "1. Studi Literatur dan Pengolahan Data",
        "uraian": "Pengolahan Dataset Citra",
        "capaian": 100,
        "status_bima": "Sudah di BIMA (lihat sslogbook.jpeg)",
        "nama_file": "(Sudah terunggah di sistem BIMA)",
        "kebutuhan_ss": "Tidak perlu SS baru (sudah ada di entri #2 pada sslogbook.jpeg).",
        "sumber": "2_fitur/chat/sslogbook.jpeg",
    },
    {
        "tanggal": "13/05/2026",
        "bulan": "Bulan 5 (Mei)",
        "tahapan": "1. Studi Literatur dan Pengolahan Data",
        "uraian": "Verifikasi struktur 6 kelas ras-gender dan pemeriksaan sampel citra wajah dataset DemogPairs (10.800 citra RGB) hasil pengolahan dataset.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-02_Dataset_DemogPairs_dan_Sampel_Kelas.png",
        "kebutuhan_ss": "Gambar ringkas struktur kelas & sampel 6 kelas DemogPairs — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-02_Dataset_DemogPairs_dan_Sampel_Kelas.png",
    },
    {
        "tanggal": "20/05/2026",
        "bulan": "Bulan 5 (Mei)",
        "tahapan": "2. Analisis Data dan Kebutuhan Model Klasifikasi Ras dan Gender",
        "uraian": "Analisis keseimbangan distribusi kelas dataset DemogPairs (1.800 citra/kelas, total 10.800) sebagai dasar penentuan skema pelatihan model.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-03_Analisis_Distribusi_Dataset_dan_Kebutuhan_Model.png",
        "kebutuhan_ss": "Grafik distribusi kelas dataset DemogPairs (1.800 citra/kelas, total 10.800) — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-03_Analisis_Distribusi_Dataset_dan_Kebutuhan_Model.png",
    },
    {
        "tanggal": "26/05/2026",
        "bulan": "Bulan 5 (Mei)",
        "tahapan": "3. Perancangan Model Klasifikasi Ras dan Gender",
        "uraian": "Perancangan Model Klasifikasi",
        "capaian": 100,
        "status_bima": "Sudah di BIMA (lihat sslogbook.jpeg)",
        "nama_file": "(Sudah terunggah di sistem BIMA)",
        "kebutuhan_ss": "Tidak perlu SS baru (sudah ada di entri #3 pada sslogbook.jpeg).",
        "sumber": "2_fitur/chat/sslogbook.jpeg",
    },
    {
        "tanggal": "15/06/2026",
        "bulan": "Bulan 6 (Jun)",
        "tahapan": "4. Penerapan Pre-Processing",
        "uraian": "Penerapan pre-processing citra wajah (resize 224x224 piksel, normalisasi piksel ViT, dan stratified split 80:20 menjadi 8.640 latih dan 2.160 uji).",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-04_Preprocessing_dan_Stratified_Split_80_20.png",
        "kebutuhan_ss": "SS kode AutoImageProcessor & train_test_split 80:20 (8.640 / 2.160) — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-04_Preprocessing_dan_Stratified_Split_80_20.png",
    },
    {
        "tanggal": "06/07/2026",
        "bulan": "Bulan 7 (Jul)",
        "tahapan": "5. Penerapan Model Ekstraksi Fitur",
        "uraian": "Ekstraksi fitur embedding 768-D token [CLS] tanpa fine-tuning menggunakan model pretrained ViT-Emotion dan ViT-Age.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-05_Ekstraksi_Fitur_ViT_Emotion_dan_Age.png",
        "kebutuhan_ss": "SS kode & output ekstraksi embedding 768-D (ViT-Emotion & ViT-Age, 10.800 citra) — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-05_Ekstraksi_Fitur_ViT_Emotion_dan_Age.png",
    },
    {
        "tanggal": "27/07/2026",
        "bulan": "Bulan 7 (Jul)",
        "tahapan": "7. Integrasi Model Ekstraksi Fitur dan Klasifikasi Ras dan Gender",
        "uraian": "Integrasi fitur cross-domain melalui concatenation embedding ViT-Emotion dan ViT-Age (1.536-D) ke dalam pipeline klasifikasi SVM.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-06_Integrasi_Fusi_1536D_dan_Alur_Metode.png",
        "kebutuhan_ss": "SS kode penggabungan fitur 1.536-D & alur metode 2 fitur — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-06_Integrasi_Fusi_1536D_dan_Alur_Metode.png",
    },
    {
        "tanggal": "10/08/2026",
        "bulan": "Bulan 8 (Agu)",
        "tahapan": "6. Penerapan Model Klasifikasi Ras dan Gender",
        "uraian": "Pelatihan dan optimasi hyperparameter SVM menggunakan Stratified 5-Fold GridSearchCV (288 konfigurasi; terbaik RBF, C=10, gamma=scale, CV 90,17%).",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-07_Training_GridSearchCV_SVM_288_Konfigurasi.png",
        "kebutuhan_ss": "SS kode GridSearchCV 288 konfigurasi & tabel 5-fold CV (90,17%) — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-07_Training_GridSearchCV_SVM_288_Konfigurasi.png",
    },
    {
        "tanggal": "24/08/2026",
        "bulan": "Bulan 8 (Agu)",
        "tahapan": "12. Publikasi Jurnal Bereputasi Internasional Terindeks Scopus",
        "uraian": "Penulisan Draf Jurnal",
        "capaian": 100,
        "status_bima": "Sudah di BIMA (lihat sslogbook.jpeg)",
        "nama_file": "(Sudah terunggah di sistem BIMA)",
        "kebutuhan_ss": "Tidak perlu SS baru (sudah ada di entri #1 pada sslogbook.jpeg).",
        "sumber": "2_fitur/chat/sslogbook.jpeg",
    },
    {
        "tanggal": "14/09/2026",
        "bulan": "Bulan 9 (Sep)",
        "tahapan": "8. Evaluasi Model Klasifikasi Ras dan Gender",
        "uraian": "Evaluasi model fusi ViT-Emotion + ViT-Age + SVM pada 2.160 citra uji (akurasi 92,08%, precision 92,10%, recall 92,08%, F1-score 92,09%) dan analisis confusion matrix.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-08_Evaluasi_Confusion_Matrix_92_08.png",
        "kebutuhan_ss": "Confusion Matrix model 2 fitur (1.989 benar / akurasi 92,08%) dari Draft ID JRC v2.0 — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-08_Evaluasi_Confusion_Matrix_92_08.png",
    },
    {
        "tanggal": "05/10/2026",
        "bulan": "Bulan 10 (Okt)",
        "tahapan": "9. Pengembangan Sistem Klasifikasi Ras dan Gender",
        "uraian": "Pengembangan prototipe sistem antarmuka klasifikasi ras dan gender berbasis web Gradio untuk inferensi dual-domain ViT + SVM.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-09_Antarmuka_Sistem_Gradio_2_Fitur.png",
        "kebutuhan_ss": "SS antarmuka web Gradio (Face Race Gender v4) untuk model 2 fitur — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.png",
    },
    {
        "tanggal": "26/10/2026",
        "bulan": "Bulan 10 (Okt)",
        "tahapan": "10. Simulasi dan Uji Coba Sistem Klasifikasi Ras dan Gender",
        "uraian": "Simulasi dan uji coba prediksi sistem klasifikasi ras dan gender menggunakan sampel citra wajah pada antarmuka Gradio.",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png",
        "kebutuhan_ss": "SS hasil simulasi prediksi Gradio pada sampel citra DemogPairs — file sudah tersedia di logbook/lampiran/.",
        "sumber": "2_fitur/logbook/lampiran/SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png",
    },
    {
        "tanggal": "08/12/2026",
        "bulan": "Bulan 12 (Des)",
        "tahapan": "12. Publikasi Jurnal Bereputasi Internasional Terindeks Scopus",
        "uraian": "Penyusunan laporan kemajuan 2 fitur, poster penelitian UNESA/BIMA, serta audit 86 referensi jurnal terindeks Scopus untuk target JEEEMI.",
        "capaian": 90,
        "status_bima": "Perlu Diinput",
        "nama_file": "DOC-01_Laporan_Kemajuan_Poster_dan_Audit_Referensi.pdf",
        "kebutuhan_ss": "Ekspor PDF Laporan Kemajuan 2 fitur atau SS Poster 2 fitur + file audit_references.txt.",
        "sumber": "2_fitur/luaran_bima/Laporan Kemajuan 2026 2 fitur - Rezky.docx & 2_fitur/luaran_bima/Poster 2 fitur - Rezky.pptx",
    },
    {
        "tanggal": "12/12/2026",
        "bulan": "Bulan 12 (Des)",
        "tahapan": "12. Publikasi Jurnal Bereputasi Internasional Terindeks Scopus",
        "uraian": "Migrasi dan finalisasi naskah artikel ilmiah skema 2 fitur ke dalam format resmi jurnal terindeks Scopus (JEEEMI 2027).",
        "capaian": 100,
        "status_bima": "Perlu Diinput",
        "nama_file": "DOC-02_Draft_Artikel_JEEEMI_2027.pdf",
        "kebutuhan_ss": "Ekspor PDF dari Draft ID/EN JEEEMI (atau SS halaman OJS submit JEEEMI jika sudah diunggah).",
        "sumber": "2_fitur/manuskrip/jeeemi/Draft ID - JEEEMI ... - v1.0.docx & 2_fitur/manuskrip/jeeemi/Draft EN - JEEEMI ... - v1.0.docx",
    },
]


CHECKLIST_ROWS = [
    ("SS-01", "SS-01_Studi_Literatur_Referensi_Scopus.png", "Screenshot (PNG)", "SS folder related_works yang memuat daftar PDF literatur acuan penelitian.", "05/05/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-02", "SS-02_Dataset_DemogPairs_dan_Sampel_Kelas.png", "Gambar Python (PNG)", "Sampel citra aktual 6 kelas DemogPairs (1.800 citra/kelas, total 10.800) dari dataset lokal.", "13/05/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-03", "SS-03_Analisis_Distribusi_Dataset_dan_Kebutuhan_Model.png", "Gambar Python (PNG)", "Grafik batang distribusi kelas DemogPairs (1.800 citra/kelas, total 10.800).", "20/05/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-04", "SS-04_Preprocessing_dan_Stratified_Split_80_20.png", "Screenshot Kode (PNG)", "Cuplikan kode AutoImageProcessor & train_test_split 80:20 (8.640 / 2.160).", "15/06/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-05", "SS-05_Ekstraksi_Fitur_ViT_Emotion_dan_Age.png", "Screenshot Kode (PNG)", "Cuplikan kode & output ekstraksi [CLS] 768-D untuk ViT-Emotion & ViT-Age (10.800 citra).", "06/07/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-06", "SS-06_Integrasi_Fusi_1536D_dan_Alur_Metode.png", "Screenshot Kode (PNG)", "Cuplikan kode penggabungan fitur 1.536-D & diagram alur metode 2 fitur.", "27/07/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-07", "SS-07_Training_GridSearchCV_SVM_288_Konfigurasi.png", "Screenshot Kode (PNG)", "Cuplikan kode GridSearchCV 288 konfigurasi & tabel hasil 5-fold CV (90,17%).", "10/08/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-08", "SS-08_Evaluasi_Confusion_Matrix_92_08.png", "Gambar (PNG)", "Confusion Matrix model 2 fitur (1.989 benar / 92,08%) diambil dari Draft ID JRC v2.0.", "14/09/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-09", "SS-09_Antarmuka_Sistem_Gradio_2_Fitur.png", "Screenshot UI (PNG)", "Screenshot antarmuka web Gradio 2-fitur (ViT-Emotion + ViT-Age + SVM).", "05/10/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("SS-10", "SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png", "Screenshot UI (PNG)", "Screenshot simulasi uji coba prediksi citra wajah pada antarmuka Gradio 2-fitur.", "26/10/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("DOC-01", "DOC-01_Laporan_Kemajuan_Poster_dan_Audit_Referensi.pdf", "Ekspor PDF", "Save as PDF dari 2_fitur/luaran_bima/Laporan Kemajuan 2026 2 fitur - Rezky.docx dan 2_fitur/luaran_bima/Poster 2 fitur - Rezky.pptx.", "08/12/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
    ("DOC-02", "DOC-02_Draft_Artikel_JEEEMI_2027.pdf", "Ekspor PDF / SS OJS", "Save as PDF dari 2_fitur/manuskrip/jeeemi/Draft ID - JEEEMI ... - v1.0.docx (atau Draft EN JEEEMI terbaru); jika sudah submit, sertakan SS bukti submit OJS JEEEMI.", "12/12/2026", "Selesai (Sudah ada di logbook/lampiran/)"),
]


PROPOSAL_GANTT = [
    (1, "Studi Literatur dan Pengolahan Data.", [1, 2, 3, 4, 5, 6]),
    (2, "Analisis Data dan Kebutuhan Model Klasifikasi Ras dan Gender.", [1, 2, 3, 4, 5, 6, 7]),
    (3, "Perancangan Model Klasifikasi Ras dan Gender.", [5, 6, 7]),
    (4, "Penerapan Pre-Processing.", [5, 6, 7, 8]),
    (5, "Penerapan Model Ekstraksi Fitur.", [5, 6, 7, 8]),
    (6, "Penerapan Model Klasifikasi Ras dan Gender.", [6, 7, 8, 9]),
    (7, "Integrasi Model Ekstraksi Fitur dan Klasifikasi Ras dan Gender.", [6, 7, 8, 9]),
    (8, "Evaluasi Model Klasifikasi Ras dan Gender.", [7, 8, 9, 10]),
    (9, "Pengembangan Sistem Klasifikasi Ras dan Gender.", [7, 8, 9, 10]),
    (10, "Simulasi dan Uji Coba Sistem Klasifikasi Ras dan Gender.", [8, 9, 10, 11]),
    (11, "Perbaikan Sistem Klasifikasi Ras dan Gender.", [9, 10, 11]),
    (12, "Publikasi Jurnal Bereputasi Internasional Terindeks Scopus", [9, 10, 11, 12]),
]


def style_sheet_header(ws, title, subtitle, headers, start_row=4):
    ws["A1"] = title
    ws["A1"].font = TITLE_FONT
    ws["A2"] = subtitle
    ws["A2"].font = SUBTITLE_FONT
    ws.row_dimensions[1].height = 24
    ws.row_dimensions[2].height = 18

    for col_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=start_row, column=col_idx, value=h)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = CELL_BORDER
    ws.row_dimensions[start_row].height = 30
    ws.freeze_panes = f"A{start_row + 1}"


def add_embedded_thumbnail(ws, row_num, col_idx, img_path: Path, max_w=740, max_h=460):
    """Embed full-resolution PNG while scaling only its display size inside the cell."""
    with PILImage.open(img_path) as im:
        orig_w, orig_h = im.size
        scale = min(max_w / orig_w, max_h / orig_h, 1.0)
        disp_w, disp_h = max(1, int(orig_w * scale)), max(1, int(orig_h * scale))

    xl_img = XLImage(str(img_path))
    xl_img.width = disp_w
    xl_img.height = disp_h

    marker = AnchorMarker(
        col=col_idx - 1,
        colOff=pixels_to_EMU(8),
        row=row_num - 1,
        rowOff=pixels_to_EMU(22),
    )
    size = XDRPositiveSize2D(cx=pixels_to_EMU(disp_w), cy=pixels_to_EMU(disp_h))
    xl_img.anchor = OneCellAnchor(_from=marker, ext=size)
    ws.add_image(xl_img)
    return disp_h


def build_workbook():
    wb = Workbook()

    # Sheet 1: Logbook_BIMA
    ws1 = wb.active
    ws1.title = "Logbook_BIMA"
    headers1 = [
        "Tanggal",
        "Uraian Kegiatan",
        "Persentase Capaian",
        "Status BIMA",
        "SS/File",
    ]
    style_sheet_header(
        ws1,
        "LOGBOOK PENELITIAN BIMA 2026 - PENDEKATAN 2 FITUR (ViT-Emotion + ViT-Age + SVM)",
        "Selaras dengan Tabel 4 Jadwal Penelitian Proposal & Form Catatan Harian BIMA (baris hijau = sudah terinput pada sslogbook.jpeg)",
        headers1,
    )

    ss_dir = OUT_DIR / "lampiran"
    for idx, row_data in enumerate(LOGBOOK_ROWS, start=1):
        r = 4 + idx
        is_existing = row_data["status_bima"].startswith("Sudah")
        row_fill = EXISTING_FILL if is_existing else (ALT_FILL if idx % 2 == 0 else WHITE_FILL)
        ss_file = ss_dir / row_data["nama_file"]
        has_png = (not is_existing) and row_data["nama_file"].endswith(".png") and ss_file.exists()

        if is_existing:
            ss_text = row_data["kebutuhan_ss"]
        elif has_png:
            ss_text = row_data["nama_file"]
        else:
            ss_text = f"{row_data['nama_file']}\n{row_data['kebutuhan_ss']}\nSumber: {row_data['sumber']}"

        values = [
            row_data["tanggal"],
            row_data["uraian"],
            row_data["capaian"],
            row_data["status_bima"],
            ss_text,
        ]
        for c_idx, val in enumerate(values, start=1):
            cell = ws1.cell(row=r, column=c_idx, value=val)
            cell.fill = row_fill
            cell.font = BOLD_FONT if c_idx in (1, 4) and is_existing else BODY_FONT
            cell.border = CELL_BORDER
            horiz = "center" if c_idx in (1, 3) else "left"
            cell.alignment = Alignment(horizontal=horiz, vertical="top", wrap_text=True)

        if has_png:
            thumb_h_px = add_embedded_thumbnail(ws1, r, 5, ss_file)
            ws1.row_dimensions[r].height = max(54, int(thumb_h_px * 0.75) + 26)
        else:
            ws1.row_dimensions[r].height = 30 if is_existing else 54

    ws1.auto_filter.ref = f"A4:E{4 + len(LOGBOOK_ROWS)}"
    widths1 = [16, 48, 18, 28, 108]
    for i, w in enumerate(widths1, start=1):
        ws1.column_dimensions[get_column_letter(i)].width = w

    # Sheet 2: Checklist_SS_dan_Dokumen
    ws2 = wb.create_sheet("Checklist_SS_dan_Dokumen")
    headers2 = [
        "No",
        "Kode",
        "Nama File Bukti Target",
        "Tipe Bukti",
        "Panduan Pengambilan SS / Pembuatan Dokumen",
        "Untuk Tanggal Logbook",
        "Status Kesiapan",
    ]
    style_sheet_header(
        ws2,
        "CHECKLIST KEBUTUHAN SCREENSHOT (SS) & DOKUMEN PENDUKUNG LOGBOOK",
        "Daftar bukti yang perlu disiapkan sebelum diunggah ke sistem Catatan Harian BIMA",
        headers2,
    )

    for idx, item in enumerate(CHECKLIST_ROWS, start=1):
        r = 4 + idx
        row_fill = ALT_FILL if idx % 2 == 0 else WHITE_FILL
        vals = [idx, *item]
        for c_idx, val in enumerate(vals, start=1):
            cell = ws2.cell(row=r, column=c_idx, value=val)
            cell.fill = WARN_FILL if c_idx == 7 and "Perlu" in str(val) else row_fill
            cell.font = BOLD_FONT if c_idx == 2 else BODY_FONT
            cell.border = CELL_BORDER
            horiz = "center" if c_idx in (1, 2, 4, 6) else "left"
            cell.alignment = Alignment(horizontal=horiz, vertical="top", wrap_text=True)
        ws2.row_dimensions[r].height = 42

    ws2.auto_filter.ref = f"A4:G{4 + len(CHECKLIST_ROWS)}"
    widths2 = [5, 9, 44, 22, 62, 16, 30]
    for i, w in enumerate(widths2, start=1):
        ws2.column_dimensions[get_column_letter(i)].width = w

    # Sheet 3: Referensi_Jadwal_Proposal
    ws3 = wb.create_sheet("Referensi_Jadwal_Proposal")
    headers3 = ["No", "Nama Kegiatan (Tabel 4 Proposal 2026)"] + [f"B{m}" for m in range(1, 13)]
    style_sheet_header(
        ws3,
        "REFERENSI JADWAL PENELITIAN PROPOSAL (TAHUN KE-1 / 2026)",
        "Acuan bulan pelaksanaan resmi dari dokumen Isian Substansi Proposal (Tabel 4)",
        headers3,
    )

    for idx, (no, kegiatan, months) in enumerate(PROPOSAL_GANTT, start=1):
        r = 4 + idx
        c_no = ws3.cell(row=r, column=1, value=no)
        c_no.alignment = Alignment(horizontal="center", vertical="center")
        c_no.font = BODY_FONT
        c_no.border = CELL_BORDER

        c_keg = ws3.cell(row=r, column=2, value=kegiatan)
        c_keg.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
        c_keg.font = BODY_FONT
        c_keg.border = CELL_BORDER

        for m in range(1, 13):
            cell = ws3.cell(row=r, column=2 + m, value="✓" if m in months else "")
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.font = BOLD_FONT if m in months else BODY_FONT
            cell.fill = GANTT_FILL if m in months else WHITE_FILL
            cell.border = CELL_BORDER
        ws3.row_dimensions[r].height = 24

    widths3 = [5, 56] + [5.5] * 12
    for i, w in enumerate(widths3, start=1):
        ws3.column_dimensions[get_column_letter(i)].width = w

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_XLSX)
    print(f"Created: {OUT_XLSX}")


if __name__ == "__main__":
    build_workbook()
