from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

DATASET_DIR = Path(r"D:\Rafy\Research\Face Race Gender v4\dataset\demogpairs")
OUT_DIR = Path(__file__).resolve().parent.parent / "lampiran"
OUT_PNG = OUT_DIR / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 20)
FONT_SUB = load_font(["segoeui.ttf", "arial.ttf"], 14)
FONT_LABEL = load_font(["segoeuib.ttf", "arialbd.ttf"], 14)
FONT_SMALL = load_font(["segoeui.ttf", "arial.ttf"], 12)


def main():
    meta_dir = DATASET_DIR / "metadata"
    img_dir = DATASET_DIR / "images"

    classes = []
    for txt_path in sorted(meta_dir.glob("*.txt")):
        lines = [l.strip() for l in txt_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        entries = lines[1:]
        picks = []
        seen_subj = set()
        for entry in entries:
            parts = entry.split(maxsplit=1)
            if len(parts) != 2:
                continue
            rel = parts[1].replace("\\", "/")
            subj = rel.split("/")[0]
            full = img_dir / rel
            if subj not in seen_subj and full.exists():
                seen_subj.add(subj)
                picks.append(full)
                if len(picks) == 2:
                    break
        classes.append((txt_path.stem, len(entries), picks))

    W, H = 1040, 535
    canvas = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(canvas)

    total = sum(c[1] for c in classes)
    draw.text(
        (36, 22),
        f"DemogPairs Dataset — {len(classes)} Kelas ({total:,} Citra)".replace(",", "."),
        font=FONT_TITLE,
        fill="#111827",
    )

    cols, thumb, gap_img, pad_x, pad_y = 3, 136, 12, 36, 68
    cell_w = 328
    cell_h = 225

    for idx, (cls_name, count, picks) in enumerate(classes):
        r, c = divmod(idx, cols)
        x0 = pad_x + c * cell_w
        y0 = pad_y + r * cell_h

        label = f"{cls_name} ({count:,} citra)".replace(",", ".")
        draw.text((x0, y0), label, font=FONT_LABEL, fill="#111827")

        for j, img_path in enumerate(picks):
            tx = x0 + j * (thumb + gap_img)
            ty = y0 + 26
            with Image.open(img_path) as im:
                fit = ImageOps.fit(im.convert("RGB"), (thumb, thumb), method=Image.Resampling.LANCZOS)
            canvas.paste(fit, (tx, ty))
            draw.rectangle([tx, ty, tx + thumb, ty + thumb], outline="#CBD5E1", width=1)

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
