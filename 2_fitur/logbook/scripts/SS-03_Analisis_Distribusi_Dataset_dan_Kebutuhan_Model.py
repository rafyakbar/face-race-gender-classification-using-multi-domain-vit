from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DATASET_META = Path(r"D:\Rafy\Research\Face Race Gender v4\dataset\demogpairs\metadata")
OUT_PNG = Path(__file__).resolve().parent.parent / "lampiran" / Path(__file__).with_suffix(".png").name


def load_font(candidates, size):
    for p in candidates:
        fp = Path(r"C:\Windows\Fonts") / p
        if fp.exists():
            return ImageFont.truetype(str(fp), size)
    return ImageFont.load_default()


FONT_TITLE = load_font(["segoeuib.ttf", "arialbd.ttf"], 19)
FONT_SUB = load_font(["segoeui.ttf", "arial.ttf"], 13)
FONT_BOLD = load_font(["segoeuib.ttf", "arialbd.ttf"], 13)
FONT_SMALL = load_font(["segoeui.ttf", "arial.ttf"], 12)


def read_class_counts():
    counts = []
    for txt in sorted(DATASET_META.glob("*.txt")):
        lines = [l.strip() for l in txt.read_text(encoding="utf-8").splitlines() if l.strip()]
        counts.append((txt.stem, len(lines) - 1))
    return counts


def main():
    counts = read_class_counts()
    total = sum(n for _, n in counts)

    W, H = 740, 440
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    draw.text(
        (36, 22),
        "Distribusi Kelas Dataset DemogPairs",
        font=FONT_TITLE,
        fill="#111827",
    )
    draw.text(
        (36, 48),
        f"Total: {total:,} Citra ({len(counts)} Kelas Seimbang)".replace(",", "."),
        font=FONT_SUB,
        fill="#4B5563",
    )

    ax_x0, ax_y0 = 170, 88
    ax_x1, ax_y1 = 600, 376
    max_val = 2100

    for tick in [0, 500, 1000, 1500, 2000]:
        gx = ax_x0 + int((tick / max_val) * (ax_x1 - ax_x0))
        draw.line([(gx, ax_y0), (gx, ax_y1)], fill="#E5E7EB", width=1)
        t_lbl = f"{tick:,}".replace(",", ".")
        draw.text((gx - 12, ax_y1 + 8), t_lbl, font=FONT_SMALL, fill="#4B5563")

    draw.line([(ax_x0, ax_y0), (ax_x0, ax_y1)], fill="#374151", width=2)
    draw.line([(ax_x0, ax_y1), (ax_x1, ax_y1)], fill="#374151", width=2)
    draw.text((ax_x0 + 145, ax_y1 + 32), "Jumlah Citra per Kelas", font=FONT_SMALL, fill="#374151")

    bar_h = 28
    step_y = 46
    for idx, (cls_name, cnt) in enumerate(counts):
        by = ax_y0 + 14 + idx * step_y
        bw = int((cnt / max_val) * (ax_x1 - ax_x0))
        draw.text((36, by + 5), cls_name, font=FONT_BOLD, fill="#111827")
        draw.rectangle([ax_x0 + 1, by, ax_x0 + bw, by + bar_h], fill="#2563EB")
        pct = cnt / total * 100
        val_txt = f"{cnt:,} ({pct:.1f}%)".replace(",", "X").replace(".", ",").replace("X", ".")
        draw.text((ax_x0 + bw + 10, by + 6), val_txt, font=FONT_SMALL, fill="#111827")

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, format="PNG")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
