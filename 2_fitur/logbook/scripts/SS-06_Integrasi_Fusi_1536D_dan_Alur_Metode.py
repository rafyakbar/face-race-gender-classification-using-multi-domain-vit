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
OUT_PNG = Path(__file__).resolve().parent.parent / "lampiran" / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 15)
FONT_MONO = load_font(["consola.ttf", "cour.ttf"], 13)
FONT_FLOW_B = load_font(["segoeuib.ttf", "arialbd.ttf"], 12)
FONT_FLOW = load_font(["segoeui.ttf", "arial.ttf"], 11)

KEYWORDS = {"for", "in", "import", "from", "if", "else"}
CALLS = {"load", "tqdm", "array", "list", "print", "shape", "keys"}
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


def draw_arrow(draw, x1, y1, x2, y2, color="#475569"):
    draw.line([(x1, y1), (x2, y2)], fill=color, width=2)
    draw.polygon([(x2, y2), (x2 - 7, y2 - 4), (x2 - 7, y2 + 4)], fill=color)


def draw_box(draw, x, y, w, h, title, sub, fill="#EFF6FF", outline="#2563EB"):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=fill, outline=outline, width=2)
    draw.text((x + 10, y + 10), title, font=FONT_FLOW_B, fill="#0F172A")
    draw.text((x + 10, y + 28), sub, font=FONT_FLOW, fill="#334155")


def main():
    nb = json.loads(NB_215.read_text(encoding="utf-8"))
    c5 = "".join(nb["cells"][5]["source"]).splitlines()
    out_lines = []
    for o in nb["cells"][5].get("outputs", []):
        if "text" in o:
            for ln in "".join(o["text"]).splitlines():
                s = ln.strip()
                if "10800/10800" in s or "Jumlah fitur" in s:
                    out_lines.append(s)

    W = 940
    line_h = 21
    code_box_h = 44 + len(c5) * line_h + 12 + len(out_lines) * line_h + 24
    flow_box_h = 185
    H = 24 + code_box_h + 18 + flow_box_h + 24

    img = Image.new("RGB", (W, H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    # Box 1: Code + Output
    y1 = 24
    draw.rounded_rectangle([24, y1, W - 24, y1 + code_box_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y1, W - 24, y1 + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y1 + 8), "1. Integrasi & Fusi Fitur Cross-Domain (Concatenation 1.536-D)", font=FONT_TITLE, fill="#0F172A")

    cy = y1 + 44
    for i, ln in enumerate(c5, start=1):
        draw.text((38, cy), f"{i:2d}", font=FONT_MONO, fill="#94A3B8")
        draw_highlighted_line(draw, 70, cy, ln)
        cy += line_h

    cy += 8
    out_h = len(out_lines) * line_h + 14
    draw.rounded_rectangle([40, cy, W - 40, cy + out_h], radius=6, fill="#F8FAFC", outline="#E2E8F0")
    oy = cy + 7
    for oln in out_lines:
        draw.text((54, oy), oln, font=FONT_MONO, fill="#0F172A")
        oy += line_h

    # Box 2: Simple Pipeline Diagram
    y2 = y1 + code_box_h + 18
    draw.rounded_rectangle([24, y2, W - 24, y2 + flow_box_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([24, y2, W - 24, y2 + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((40, y2 + 8), "2. Alur Metode Dual-Domain ViT + SVM", font=FONT_TITLE, fill="#0F172A")

    fy = y2 + 56
    # Input
    draw_box(draw, 44, fy + 24, 132, 56, "DemogPairs", "10.800 (224x224)", fill="#F8FAFC", outline="#64748B")
    # Split lines to ViT-Emotion & ViT-Age
    draw.line([(176, fy + 52), (198, fy + 52)], fill="#475569", width=2)
    draw.line([(198, fy + 24), (198, fy + 84)], fill="#475569", width=2)
    draw_arrow(draw, 198, fy + 24, 220, fy + 24)
    draw_arrow(draw, 198, fy + 84, 220, fy + 84)

    draw_box(draw, 220, fy - 4, 165, 52, "ViT-Emotion", "768-D [CLS] Dinamis", fill="#EFF6FF", outline="#2563EB")
    draw_box(draw, 220, fy + 58, 165, 52, "ViT-Age", "768-D [CLS] Morfologis", fill="#EFF6FF", outline="#2563EB")

    # Merge to Concat
    draw.line([(385, fy + 22), (408, fy + 22)], fill="#475569", width=2)
    draw.line([(385, fy + 84), (408, fy + 84)], fill="#475569", width=2)
    draw.line([(408, fy + 22), (408, fy + 84)], fill="#475569", width=2)
    draw_arrow(draw, 408, fy + 52, 430, fy + 52)

    draw_box(draw, 430, fy + 24, 145, 56, "Feature Fusion", "Concat (1.536-D)", fill="#ECFDF5", outline="#059669")
    draw_arrow(draw, 575, fy + 52, 598, fy + 52)

    draw_box(draw, 598, fy + 24, 150, 56, "SVM + GridSearch", "5-Fold CV (288 cfg)", fill="#FFFBEB", outline="#D97706")
    draw_arrow(draw, 748, fy + 52, 770, fy + 52)

    draw_box(draw, 770, fy + 24, 126, 56, "Klasifikasi", "6 Kelas (92,08%)", fill="#EEF2FF", outline="#4F46E5")

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
