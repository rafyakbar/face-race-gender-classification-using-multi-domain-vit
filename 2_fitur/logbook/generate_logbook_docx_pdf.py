"""Generate Word (.docx) logbook, plus Word-first SS documents converted to PDF."""

import json
import subprocess
from pathlib import Path
from PIL import Image as PILImage
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Inches, Pt, RGBColor

from generate_logbook import CHECKLIST_ROWS, LOGBOOK_ROWS, OUT_DIR


OUT_DOCX = OUT_DIR / "Logbook Rezky 2 Fitur.docx"
SS_DIR = OUT_DIR / "lampiran"
SS10_MANIFEST = SS_DIR / "SS-10_Percobaan_hasil.json"
SS10_MAIN = "SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png"


SS_EXPLANATIONS = {
    "SS-01_Studi_Literatur_Referensi_Scopus.png": (
        "SS-01 | Studi Literatur Referensi Terindeks Scopus",
        "Tangkapan layar koleksi artikel acuan utama (related works) yang dikaji pada tahap awal penelitian. "
        "Literatur mencakup arsitektur Vision Transformer (ViT), representasi fitur ekspresi wajah dan estimasi usia, "
        "fusi fitur lintas domain (cross-domain feature fusion), serta evaluasi bias demografis ras dan gender pada citra wajah.",
    ),
    "SS-02_Dataset_DemogPairs_dan_Sampel_Kelas.png": (
        "SS-02 | Verifikasi Struktur 6 Kelas dan Sampel Citra DemogPairs",
        "Visualisasi sampel citra wajah aktual dari 6 kelas seimbang pada dataset DemogPairs: "
        "Asian_Females, Asian_Males, Black_Females, Black_Males, White_Females, dan White_Males. "
        "Setiap kelas berisi 1.800 citra RGB dengan total keseluruhan 10.800 citra yang telah diverifikasi pasca-pengolahan dataset.",
    ),
    "SS-03_Analisis_Distribusi_Dataset_dan_Kebutuhan_Model.png": (
        "SS-03 | Analisis Keseimbangan Distribusi Kelas Dataset DemogPairs",
        "Grafik batang horizontal distribusi jumlah citra pada keenam kelas ras-gender dataset DemogPairs. "
        "Seluruh kelas memiliki proporsi identik sebesar 1.800 citra (16,7% per kelas dari total 10.800 citra), "
        "sehingga bebas dari ketimpangan kelas (class imbalance) dan siap digunakan sebagai dasar perancangan skema pelatihan model.",
    ),
    "SS-04_Preprocessing_dan_Stratified_Split_80_20.png": (
        "SS-04 | Implementasi Pre-Processing Citra dan Stratified Split 80:20",
        "Cuplikan kode pre-processing menggunakan AutoImageProcessor (resize citra ke 224x224 piksel serta normalisasi piksel standar ViT) "
        "dan pembagian data menggunakan train_test_split dengan parameter stratify=y dan test_size=0.2 (random_state=42). "
        "Dataset terbagi secara proporsional menjadi 8.640 citra latih dan 2.160 citra uji.",
    ),
    "SS-05_Ekstraksi_Fitur_ViT_Emotion_dan_Age.png": (
        "SS-05 | Ekstraksi Fitur Embedding 768-D Menggunakan ViT-Emotion dan ViT-Age",
        "Cuplikan kode dan log eksekusi ekstraksi fitur tanpa fine-tuning (frozen pretrained backbone) "
        "menggunakan model ViT-Emotion (trpakov/vit-face-expression) dan ViT-Age (nateraw/vit-age-classifier). "
        "Token [CLS] pada lapisan akhir menghasilkan vektor embedding berdimensi (768,) untuk seluruh 10.800 citra dari masing-masing domain.",
    ),
    "SS-06_Integrasi_Fusi_1536D_dan_Alur_Metode.png": (
        "SS-06 | Integrasi Fusi Fitur Lintas Domain 1.536-D dan Alur Metode",
        "Cuplikan kode penggabungan (concatenation) vektor embedding ViT-Emotion (768-D) dan ViT-Age (768-D) menjadi representasi gabungan 1.536-D, "
        "disertai diagram alur metode 2 fitur mulai dari citra input 224x224, ekstraksi dual-domain ViT, fusi 1.536-D, hingga klasifikasi SVM 6 kelas.",
    ),
    "SS-07_Training_GridSearchCV_SVM_288_Konfigurasi.png": (
        "SS-07 | Pelatihan dan Optimasi Hyperparameter SVM via Stratified 5-Fold GridSearchCV",
        "Cuplikan kode pencarian hyperparameter menggunakan GridSearchCV (288 kombinasi parameter kernel, C, gamma, scaler, dan PCA) "
        "dengan skema Stratified 5-Fold Cross-Validation pada data latih 8.640 citra. "
        "Konfigurasi terbaik diperoleh pada kernel RBF, C=10, gamma='scale', tanpa PCA/scaler dengan rata-rata akurasi CV sebesar 90,17%.",
    ),
    "SS-08_Evaluasi_Confusion_Matrix_92_08.png": (
        "SS-08 | Evaluasi Confusion Matrix Model Fusi 2 Fitur (Akurasi Uji 92,08%)",
        "Confusion matrix hasil evaluasi pada 2.160 citra uji yang belum pernah dilihat model selama pelatihan. "
        "Total prediksi benar pada diagonal utama mencapai 1.989 dari 2.160 citra (akurasi 92,08%, precision 92,10%, recall 92,08%, F1-score 92,09%), "
        "menunjukkan konsistensi performa tinggi di seluruh 6 kelas ras dan gender.",
    ),
    "SS-09_Antarmuka_Sistem_Gradio_2_Fitur.png": (
        "SS-09 | Antarmuka Prototipe Sistem Klasifikasi Berbasis Web Gradio (2 Fitur)",
        "Tampilan antarmuka web Gradio berjudul 'Pendekatan Multi-Domain Semantic Fusion Berbasis Vision Transformer untuk Pengenalan Ras dan Gender Berdasarkan Citra Wajah'. "
        "Sistem memuat ekstraktor dual-domain ViT-Emotion + ViT-Age dan model SVM terbaik (C=10, kernel RBF, gamma='scale') untuk inferensi interaktif.",
    ),
    "SS-10_Simulasi_Uji_Coba_Prediksi_Sistem.png": (
        "SS-10 | Simulasi Uji Coba Prediksi Sistem pada Citra Uji Baru (6 Percobaan)",
        "Hasil simulasi uji coba inferensi langsung pada antarmuka Gradio menggunakan 6 citra uji di luar data latih (unseen test set), satu citra untuk setiap kelas ras-gender DemogPairs. "
        "Setiap percobaan memproses citra wajah melalui pipeline ViT-Emotion + ViT-Age (1.536-D) + SVM dan ditampilkan sebagai gambar terpisah di bawah ini; seluruh percobaan diprediksi sesuai kelas aktualnya (6/6 benar) dengan tingkat kepercayaan antara 82% hingga 100%.",
    ),
}


def set_cell_shading(cell, fill_hex: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=110, right=110) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="D0D7DE") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def set_repeat_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def prevent_row_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def add_run_styled(paragraph, text: str, size=9.5, bold=False, italic=False, color_hex="111827"):
    run = paragraph.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor.from_string(color_hex)
    return run


def fit_image_cm(orig_w: int, orig_h: int, max_w_cm: float, max_h_cm: float) -> tuple[float, float]:
    """Scale an image to fit inside a box while preserving its aspect ratio (values in cm)."""
    scale = min(max_w_cm / orig_w, max_h_cm / orig_h)
    return orig_w * scale, orig_h * scale


def add_bottom_border(paragraph, color="CBD5E1", size="6") -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_explanation_box(doc: Document, explanation: str, width_cm: float) -> None:
    """Add the shaded 'Penjelasan Bukti Kegiatan' table shared by every SS document."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table, color="CBD5E1")
    cell = table.rows[0].cells[0]
    cell.width = Cm(width_cm)
    set_cell_shading(cell, "F8FAFC")
    set_cell_margins(cell, top=110, bottom=110, left=140, right=140)

    p_head = cell.paragraphs[0]
    p_head.paragraph_format.space_before = Pt(0)
    p_head.paragraph_format.space_after = Pt(3)
    add_run_styled(p_head, "Penjelasan Bukti Kegiatan:", size=9.5, bold=True, color_hex="1F4E78")

    p_desc = cell.add_paragraph()
    p_desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_desc.paragraph_format.space_before = Pt(0)
    p_desc.paragraph_format.space_after = Pt(0)
    add_run_styled(p_desc, explanation, size=9)


def load_ss10_trials() -> list[tuple[Path, str]]:
    """Read the SS-10 manifest and return (image, caption) pairs for the separate trial figures."""
    if not SS10_MANIFEST.exists():
        return []
    trials = json.loads(SS10_MANIFEST.read_text(encoding="utf-8"))
    figures = []
    for t in trials:
        img_path = SS_DIR / t["file"]
        if not img_path.exists():
            continue
        mark = "BENAR" if t["predicted"] == t["actual"] else "SALAH"
        caption = (
            f"Percobaan {t['n']}  |  Aktual: {t['actual']}  |  "
            f"Prediksi: {t['predicted']} ({t['confidence']})  [{mark}]"
        )
        figures.append((img_path, caption))
    return figures


def build_ss_docx(
    png_path: Path,
    row_info: dict,
    title: str,
    explanation: str,
    extra_images: list[tuple[Path, str]] | None = None,
) -> Path:
    """Create the natural A4 Word document for one SS screenshot.

    When ``extra_images`` is given (SS-10), each trial is rendered as a separate captioned
    figure instead of a single summary image.
    """
    with PILImage.open(png_path) as im:
        orig_w, orig_h = im.size
    is_wide = (not extra_images) and orig_w > orig_h * 1.1

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10)

    section = doc.sections[0]
    if is_wide:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(29.7)
        section.page_height = Cm(21.0)
        margin_side, margin_tb = Cm(1.4), Cm(1.2)
        max_img_w, max_img_h = 26.9, 11.6
    else:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        margin_side, margin_tb = Cm(1.8), Cm(1.5)
        max_img_w, max_img_h = 17.4, 19.0
    section.left_margin = margin_side
    section.right_margin = margin_side
    section.top_margin = margin_tb
    section.bottom_margin = margin_tb

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    add_run_styled(p_title, title, size=13, bold=True, color_hex="1F4E78")

    tanggal = row_info.get("tanggal", "-")
    tahapan = row_info.get("tahapan", "-")
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(0)
    p_meta.paragraph_format.space_after = Pt(10)
    add_run_styled(
        p_meta,
        f"Tanggal Logbook: {tanggal}   |   Tahapan: {tahapan}",
        size=9,
        italic=True,
        color_hex="4B5563",
    )
    add_bottom_border(p_meta)

    if extra_images:
        add_explanation_box(doc, explanation, max_img_w)
        for img_path, caption in extra_images:
            p_cap = doc.add_paragraph()
            p_cap.paragraph_format.keep_with_next = True
            p_cap.paragraph_format.space_before = Pt(10)
            p_cap.paragraph_format.space_after = Pt(2)
            add_run_styled(p_cap, caption, size=9.5, bold=True, color_hex="1F4E78")

            with PILImage.open(img_path) as im:
                img_w, img_h = im.size
            img_w_cm, _ = fit_image_cm(img_w, img_h, max_img_w, 9.0)

            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.keep_together = True
            p_img.paragraph_format.space_before = Pt(0)
            p_img.paragraph_format.space_after = Pt(4)
            p_img.add_run().add_picture(str(img_path), width=Cm(img_w_cm))
    else:
        img_w_cm, _ = fit_image_cm(orig_w, orig_h, max_img_w, max_img_h)
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(10)
        p_img.add_run().add_picture(str(png_path), width=Cm(img_w_cm))

        add_explanation_box(doc, explanation, max_img_w)

    docx_path = png_path.with_suffix(".docx")
    doc.save(docx_path)
    return docx_path


def build_ss_docx_files() -> list[Path]:
    """Build a Word document for every SS-*.png screenshot (SS-10 uses its separate trial images)."""
    row_by_file = {row["nama_file"]: row for row in LOGBOOK_ROWS}
    created: list[Path] = []
    for png_path in sorted(SS_DIR.glob("SS-*.png")):
        if png_path.name.startswith("SS-10_Percobaan_"):
            continue
        row_info = row_by_file.get(png_path.name, {})
        title, explanation = SS_EXPLANATIONS.get(
            png_path.name,
            (png_path.stem, row_info.get("uraian", "")),
        )
        extra = load_ss10_trials() if png_path.name == SS10_MAIN else None
        created.append(build_ss_docx(png_path, row_info, title, explanation, extra_images=extra))
    return created


def convert_ss_docx_to_pdf() -> list[Path]:
    """Convert every SS-*.docx to PDF through Microsoft Word (COM), so the PDF matches the Word layout."""
    docx_files = sorted(SS_DIR.glob("SS-*.docx"))
    if not docx_files:
        return []

    ss_dir_ps = str(SS_DIR.resolve()).replace("'", "''")
    ps_script = f"""
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {{
    Get-ChildItem -Path '{ss_dir_ps}' -Filter 'SS-*.docx' | ForEach-Object {{
        $doc = $word.Documents.Open($_.FullName, $false, $true)
        $pdf = [System.IO.Path]::ChangeExtension($_.FullName, '.pdf')
        $doc.ExportAsFixedFormat($pdf, 17)
        $doc.Close($false)
    }}
}} finally {{
    $word.Quit()
}}
"""
    subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", ps_script],
        check=True,
    )
    return [p.with_suffix(".pdf") for p in docx_files]


def build_word_logbook() -> Path:
    """Create the Word (.docx) version of the BIMA 2026 2-feature logbook."""
    doc = Document()

    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Cm(29.7)
    section.page_height = Cm(21.0)
    section.top_margin = Cm(1.4)
    section.bottom_margin = Cm(1.4)
    section.left_margin = Cm(1.4)
    section.right_margin = Cm(1.4)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_after = Pt(2)
    add_run_styled(
        p_title,
        "LOGBOOK PENELITIAN BIMA 2026 - PENDEKATAN 2 FITUR (ViT-Emotion + ViT-Age + SVM)",
        size=13,
        bold=True,
        color_hex="1F4E78",
    )

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(8)
    add_run_styled(
        p_sub,
        "Selaras dengan Tabel 4 Jadwal Penelitian Proposal & Form Catatan Harian BIMA (dimulai 05/05/2026; baris hijau = sudah terinput pada sslogbook.jpeg)",
        size=9.5,
        italic=True,
        color_hex="4B5563",
    )

    # Usable width on A4 landscape with 1.4 cm margins = 26.9 cm
    col_widths_cm = [2.4, 7.6, 2.3, 4.0, 10.6]
    headers = ["Tanggal", "Uraian Kegiatan", "Persentase Capaian", "Status BIMA", "SS/File"]

    table = doc.add_table(rows=1, cols=5)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_borders(table)

    hdr_row = table.rows[0]
    set_repeat_header(hdr_row)
    prevent_row_split(hdr_row)
    for idx, title in enumerate(headers):
        cell = hdr_row.cells[idx]
        cell.width = Cm(col_widths_cm[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "1F4E78")
        set_cell_margins(cell, top=90, bottom=90, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run_styled(p, title, size=10, bold=True, color_hex="FFFFFF")

    for idx, row_data in enumerate(LOGBOOK_ROWS, start=1):
        is_existing = row_data["status_bima"].startswith("Sudah")
        fill_hex = "E2EFDA" if is_existing else ("F8FAFC" if idx % 2 == 0 else "FFFFFF")
        ss_file = SS_DIR / row_data["nama_file"]
        has_png = (not is_existing) and row_data["nama_file"].endswith(".png") and ss_file.exists()

        row = table.add_row()
        prevent_row_split(row)

        vals = [
            row_data["tanggal"],
            row_data["uraian"],
            f"{row_data['capaian']}%",
            row_data["status_bima"],
        ]
        for c_idx, val in enumerate(vals):
            cell = row.cells[c_idx]
            cell.width = Cm(col_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_shading(cell, fill_hex)
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in (0, 2) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_run_styled(
                p,
                val,
                size=9.5,
                bold=(is_existing and c_idx in (0, 3)),
            )

        ss_cell = row.cells[4]
        ss_cell.width = Cm(col_widths_cm[4])
        ss_cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
        set_cell_shading(ss_cell, fill_hex)
        set_cell_margins(ss_cell)
        p_ss = ss_cell.paragraphs[0]
        p_ss.paragraph_format.space_before = Pt(0)
        p_ss.paragraph_format.space_after = Pt(4 if has_png else 0)

        if is_existing:
            add_run_styled(p_ss, row_data["kebutuhan_ss"], size=9.0)
        elif has_png:
            pdf_name = ss_file.with_suffix(".pdf").name
            add_run_styled(p_ss, f"{row_data['nama_file']}  |  {pdf_name}", size=8.5, bold=True, color_hex="1F4E78")
            with PILImage.open(ss_file) as im:
                orig_w, orig_h = im.size
            max_w_in = 3.9
            max_h_in = 2.45
            scale = min(max_w_in / orig_w, max_h_in / orig_h)
            disp_w = orig_w * scale
            p_img = ss_cell.add_paragraph()
            p_img.paragraph_format.space_before = Pt(0)
            p_img.paragraph_format.space_after = Pt(0)
            p_img.add_run().add_picture(str(ss_file), width=Inches(disp_w))
        else:
            add_run_styled(p_ss, f"{row_data['nama_file']}\n", size=9.0, bold=True)
            add_run_styled(p_ss, f"{row_data['kebutuhan_ss']}\nSumber: {row_data['sumber']}", size=8.5)

    # Page 2: Checklist SS & Dokumen
    doc.add_page_break()
    p_chk = doc.add_paragraph()
    p_chk.paragraph_format.space_after = Pt(6)
    add_run_styled(
        p_chk,
        "CHECKLIST KEBUTUHAN SCREENSHOT (SS PNG/PDF) & DOKUMEN PENDUKUNG LOGBOOK",
        size=12,
        bold=True,
        color_hex="1F4E78",
    )

    chk_widths_cm = [1.1, 1.8, 7.0, 3.2, 8.2, 2.4, 3.2]
    chk_headers = ["No", "Kode", "Nama File Bukti Target", "Tipe Bukti", "Panduan Pengambilan SS / Pembuatan Dokumen", "Tanggal", "Status"]
    chk_table = doc.add_table(rows=1, cols=7)
    chk_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    chk_table.autofit = False
    set_table_borders(chk_table)

    chk_hdr = chk_table.rows[0]
    set_repeat_header(chk_hdr)
    prevent_row_split(chk_hdr)
    for idx, title in enumerate(chk_headers):
        cell = chk_hdr.cells[idx]
        cell.width = Cm(chk_widths_cm[idx])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, "1F4E78")
        set_cell_margins(cell, top=80, bottom=80, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        add_run_styled(p, title, size=9.5, bold=True, color_hex="FFFFFF")

    for idx, item in enumerate(CHECKLIST_ROWS, start=1):
        row = chk_table.add_row()
        prevent_row_split(row)
        fill_hex = "F8FAFC" if idx % 2 == 0 else "FFFFFF"
        vals = [str(idx), *item]
        for c_idx, val in enumerate(vals):
            cell = row.cells[c_idx]
            cell.width = Cm(chk_widths_cm[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            set_cell_shading(cell, fill_hex)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in (0, 1, 3, 5) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            add_run_styled(p, val, size=8.5, bold=(c_idx == 1))

    doc.save(OUT_DOCX)
    return OUT_DOCX


if __name__ == "__main__":
    ss_docx = build_ss_docx_files()
    ss_pdfs = convert_ss_docx_to_pdf()
    docx_path = build_word_logbook()
    print(f"Created {len(ss_docx)} SS Word documents and {len(ss_pdfs)} SS PDFs in: {SS_DIR}")
    print(f"Created Word logbook: {docx_path}")
