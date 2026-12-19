import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parents[3]
NB_EMO = REPO_ROOT / "3_fitur" / "experiment" / "code" / "1.1_vit-emotion_demogpairs.ipynb"
NB_AGE = REPO_ROOT / "3_fitur" / "experiment" / "code" / "1.1_vit-age_demogpairs.ipynb"
OUT_PNG = Path(__file__).resolve().parent.parent / "lampiran" / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 15)
FONT_MONO = load_font(["consola.ttf", "cour.ttf"], 13)

KEYWORDS = {
    "if", "elif", "else", "for", "in", "is", "not", "None", "True", "False",
    "return", "with", "as", "import", "from", "def", "raise",
}
CALLS = {
    "from_pretrained", "to", "makedirs", "perf_counter", "tqdm",
    "extract_vit_features", "seconds_to_time", "save_json", "dump", "len", "round", "str",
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


def extract_nb_block(nb_path):
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    c3 = "".join(nb["cells"][3]["source"]).splitlines()
    c8 = "".join(nb["cells"][8]["source"]).splitlines()

    prog_line = ""
    shape_line = ""
    for o in nb["cells"][8].get("outputs", []):
        if "text" in o:
            for l in "".join(o["text"]).splitlines():
                if "10800/10800" in l:
                    # Compact tqdm bar to fit cleanly without wrapping
                    prog_line = re.sub(r"\|█+\|", "|████████████████████████████|", l.strip())
        elif "data" in o and "text/plain" in o["data"]:
            val = "".join(o["data"]["text/plain"]).strip()
            if val.startswith("((768,)"):
                shape_line = val

    code_lines = c3 + [""] + c8
    out_lines = [l for l in (prog_line, shape_line) if l]
    return code_lines, out_lines


def draw_section(draw, x, y, w, title, code_lines, out_lines, line_h=20):
    box_h = 44 + len(code_lines) * line_h + 12 + len(out_lines) * line_h + 24
    draw.rounded_rectangle([x, y, x + w, y + box_h], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=1)
    draw.rectangle([x, y, x + w, y + 34], fill="#F1F5F9", outline="#CBD5E1")
    draw.text((x + 16, y + 8), title, font=FONT_TITLE, fill="#0F172A")

    cy = y + 44
    for idx, ln in enumerate(code_lines, start=1):
        draw.text((x + 14, cy), f"{idx:2d}", font=FONT_MONO, fill="#94A3B8")
        draw_highlighted_line(draw, x + 46, cy, ln)
        cy += line_h

    cy += 8
    out_h = len(out_lines) * line_h + 14
    draw.rounded_rectangle([x + 16, cy, x + w - 16, cy + out_h], radius=6, fill="#F8FAFC", outline="#E2E8F0")
    oy = cy + 7
    for oln in out_lines:
        draw.text((x + 28, oy), oln, font=FONT_MONO, fill="#0F172A")
        oy += line_h
    return box_h


def main():
    emo_code, emo_out = extract_nb_block(NB_EMO)
    age_code, age_out = extract_nb_block(NB_AGE)

    W = 960
    line_h = 20
    h1 = 44 + len(emo_code) * line_h + 12 + len(emo_out) * line_h + 24
    h2 = 44 + len(age_code) * line_h + 12 + len(age_out) * line_h + 24
    H = 24 + h1 + 18 + h2 + 24

    img = Image.new("RGB", (W, H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    y1 = 24
    draw_section(
        draw, 24, y1, W - 48,
        "1. Ekstraksi Fitur ViT-Emotion (dima806/facial_emotions_image_detection)",
        emo_code, emo_out, line_h=line_h,
    )
    y2 = y1 + h1 + 18
    draw_section(
        draw, 24, y2, W - 48,
        "2. Ekstraksi Fitur ViT-Age (dima806/facial_age_image_detection)",
        age_code, age_out, line_h=line_h,
    )

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
