import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[3]
EXTRACTION_PY = REPO_ROOT / "3_fitur" / "experiment" / "code" / "utils" / "extraction.py"
NB_215 = (
    REPO_ROOT
    / "3_fitur"
    / "experiment"
    / "code"
    / "archive"
    / "notebook_old"
    / "2.1.5_svm_vit-emotion-age_demogpairs.ipynb"
)
OUT_PNG = Path(__file__).resolve().parent.parent / "lampiran" / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 15)
FONT_MONO = load_font(["consola.ttf", "cour.ttf"], 14)

KEYWORDS = {
    "if", "elif", "else", "for", "in", "is", "not", "None", "True", "False",
    "return", "with", "as", "import", "from", "def", "raise",
}
CALLS = {
    "AutoImageProcessor", "from_pretrained", "get_image_processor", "open",
    "fromarray", "convert", "processor", "to", "no_grad", "array",
    "train_test_split", "print", "len", "isinstance", "getattr",
}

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


def read_snippets():
    lines = EXTRACTION_PY.read_text(encoding="utf-8").splitlines()
    # Lines 53-77 cover processor setup, RGB conversion, and ViT preprocessing
    prep_lines = lines[52:77]

    nb = json.loads(NB_215.read_text(encoding="utf-8"))
    split_cell = next(c for c in nb["cells"] if "train_test_split" in "".join(c.get("source", [])) and c["cell_type"] == "code" and "X_train" in "".join(c.get("source", [])))
    split_lines = "".join(split_cell["source"]).splitlines()
    out_lines = []
    for out in split_cell.get("outputs", []):
        if "text" in out:
            out_lines.extend("".join(out["text"]).splitlines())

    return prep_lines, split_lines, out_lines


def main():
    prep_lines, split_lines, out_lines = read_snippets()

    line_h = 22
    pad_x = 24
    # Calculate dimensions cleanly
    prep_h = 40 + len(prep_lines) * line_h + 18
    split_h = 40 + len(split_lines) * line_h + 38 + len(out_lines) * line_h + 18
    W = 920
    H = 24 + prep_h + 18 + split_h + 24

    img = Image.new("RGB", (W, H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    # Box 1: Preprocessing code
    y = 24
    draw.rounded_rectangle([24, y, W - 24, y + prep_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y, W - 24, y + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y + 8), "1. Pre-Processing Citra (AutoImageProcessor & RGB Conversion)", font=FONT_TITLE, fill="#0F172A")

    cy = y + 46
    for i, ln in enumerate(prep_lines, start=53):
        draw.text((38, cy), f"{i:2d}", font=FONT_MONO, fill="#94A3B8")
        draw_highlighted_line(draw, 72, cy, ln)
        cy += line_h

    # Box 2: Stratified Split 80:20 code + output
    y2 = y + prep_h + 18
    draw.rounded_rectangle([24, y2, W - 24, y2 + split_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y2, W - 24, y2 + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y2 + 8), "2. Stratified Train-Test Split 80:20", font=FONT_TITLE, fill="#0F172A")

    cy2 = y2 + 46
    for i, ln in enumerate(split_lines, start=1):
        draw.text((38, cy2), f"{i:2d}", font=FONT_MONO, fill="#94A3B8")
        draw_highlighted_line(draw, 72, cy2, ln)
        cy2 += line_h

    # Cell output box
    cy2 += 8
    out_box_h = len(out_lines) * line_h + 14
    draw.rounded_rectangle([40, cy2, W - 40, cy2 + out_box_h], radius=6, fill="#F8FAFC", outline="#E2E8F0")
    oy = cy2 + 7
    for oln in out_lines:
        draw.text((54, oy), f"Output: {oln}", font=FONT_MONO, fill="#0F172A")
        oy += line_h

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
