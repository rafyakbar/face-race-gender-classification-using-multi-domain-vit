import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[3]
NB_215 = (
    REPO_ROOT
    / "3_fitur"
    / "experiment"
    / "code"
    / "archive"
    / "notebook_old"
    / "2.1.5_svm_vit-emotion-age_demogpairs.ipynb"
)
MD_215 = (
    REPO_ROOT
    / "3_fitur"
    / "experiment"
    / "code"
    / "archive"
    / "md_old"
    / "svm"
    / "2.1.5_svm_vit-emotion-age.md"
)
OUT_PNG = Path(__file__).resolve().parent.parent / "lampiran" / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 15)
FONT_MONO = load_font(["consola.ttf", "cour.ttf"], 13)
FONT_TBL_B = load_font(["segoeuib.ttf", "arialbd.ttf"], 12)
FONT_TBL = load_font(["segoeui.ttf", "arial.ttf"], 12)

KEYWORDS = {"from", "import", "for", "in", "None", "True", "False"}
CALLS = {"MinMaxScaler", "PCA", "SVC", "Pipeline", "StratifiedKFold", "GridSearchCV", "cpu_count", "ParameterGrid", "print", "str", "split", "int", "len"}
TOKEN_RE = re.compile(r'(#.*$|\"[^\"]*\"|\'[^\']*\'|\b\w+\b|\s+|.)')


def draw_highlighted_line(draw, x0, y0, line):
    if line.lstrip().startswith("#"):
        draw.text((x0, y0), line, font=FONT_MONO, fill="#6A9955")
        return
    x = x0
    for tok in TOKEN_RE.findall(line):
        if tok.startswith("#"):
            color = "#6A9955"
        elif tok.startswith(('"', "'")):
            color = "#A31515"
        elif tok in KEYWORDS:
            color = "#0000FF"
        elif tok in CALLS:
            color = "#795E26"
        elif re.fullmatch(r"\d+(\.\d+)?", tok):
            color = "#098658"
        else:
            color = "#1F2937"
        draw.text((x, y0), tok, font=FONT_MONO, fill=color)
        x += draw.textlength(tok, font=FONT_MONO)


def parse_top_cv_rows():
    text = MD_215.read_text(encoding="utf-8")
    # Grab rows from the 5-Fold CV HTML table
    idx = text.find('<th style="border: 1px solid black; padding: 8px; width: 5%; text-align: left;">No</th>')
    table_html = text[idx:]
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", table_html, flags=re.S):
        tds = [re.sub(r"<[^>]+>", "", td).strip() for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, flags=re.S)]
        if len(tds) == 8:
            rows.append(tds)
    # Keep top 3, ellipsis, bottom 1
    return rows[:3] + [rows[3]] + [rows[-1]]


def main():
    nb = json.loads(NB_215.read_text(encoding="utf-8"))
    c9 = "".join(nb["cells"][9]["source"]).splitlines()
    out_c9 = "".join(nb["cells"][9]["outputs"][0]["text"]).strip()
    cv_rows = parse_top_cv_rows()

    W = 1090
    line_h = 19
    code_box_h = 44 + len(c9) * line_h + 12 + line_h + 22
    tbl_row_h = 28
    tbl_box_h = 44 + (len(cv_rows) + 1) * tbl_row_h + 20
    H = 24 + code_box_h + 18 + tbl_box_h + 24

    img = Image.new("RGB", (W, H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    # Box 1: GridSearchCV code + output
    y1 = 24
    draw.rounded_rectangle([24, y1, W - 24, y1 + code_box_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y1, W - 24, y1 + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y1 + 8), "1. Konfigurasi Pipeline SVM & GridSearchCV (5-Fold Stratified CV)", font=FONT_TITLE, fill="#0F172A")

    cy = y1 + 44
    for i, ln in enumerate(c9, start=1):
        draw.text((38, cy), f"{i:2d}", font=FONT_MONO, fill="#94A3B8")
        draw_highlighted_line(draw, 70, cy, ln)
        cy += line_h

    cy += 8
    draw.rounded_rectangle([40, cy, W - 40, cy + line_h + 12], radius=6, fill="#F8FAFC", outline="#E2E8F0")
    draw.text((54, cy + 6), f"Output: {out_c9}", font=FONT_MONO, fill="#0F172A")

    # Box 2: Top 5-Fold CV table results
    y2 = y1 + code_box_h + 18
    draw.rounded_rectangle([24, y2, W - 24, y2 + tbl_box_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y2, W - 24, y2 + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y2 + 8), "2. Hasil Evaluasi 5-Fold Cross-Validation (288 Konfigurasi)", font=FONT_TITLE, fill="#0F172A")

    tx = 40
    ty = y2 + 46
    col_w = [38, 630, 56, 56, 56, 56, 56, 62]
    headers = ["No", "Params", "Fold 1", "Fold 2", "Fold 3", "Fold 4", "Fold 5", "Mean"]

    cx = tx
    for h, w in zip(headers, col_w):
        draw.rectangle([cx, ty, cx + w, ty + tbl_row_h], fill="#1F4E78", outline="#CBD5E1")
        draw.text((cx + 8, ty + 6), h, font=FONT_TBL_B, fill="#FFFFFF")
        cx += w

    for r_idx, row in enumerate(cv_rows):
        ry = ty + (r_idx + 1) * tbl_row_h
        bg = "#E2EFDA" if r_idx == 0 else ("#F8FAFC" if r_idx % 2 == 1 else "#FFFFFF")
        cx = tx
        for c_idx, (val, w) in enumerate(zip(row, col_w)):
            draw.rectangle([cx, ry, cx + w, ry + tbl_row_h], fill=bg, outline="#E2E8F0")
            f = FONT_TBL_B if r_idx == 0 else FONT_TBL
            draw.text((cx + 8, ry + 6), val, font=f, fill="#0F172A")
            cx += w

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
