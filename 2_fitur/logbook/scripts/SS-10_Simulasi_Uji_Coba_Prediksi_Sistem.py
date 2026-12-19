"""Capture SS-10: Gradio live prediction simulation on six unseen DemogPairs test images (one per class)."""

import importlib.util
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright
from sklearn.model_selection import train_test_split

SCRIPTS_DIR = Path(__file__).resolve().parent
SS_DIR = SCRIPTS_DIR.parent / "lampiran"
SS09_PY = SCRIPTS_DIR / "SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py"
OUT_PNG = SS_DIR / Path(__file__).with_suffix(".png").name
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

FONT_REG = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def load_ss09_module():
    spec = importlib.util.spec_from_file_location("ss09_app", SS09_PY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def select_test_samples(mod) -> list[dict]:
    """Pick one held-out test image per class using the same stratified split as the trained SVM."""
    data = []
    for cls_name in mod.DEMOGPAIRS_CLASSES:
        meta = mod.V4_DIR / "dataset" / "demogpairs" / "metadata" / f"{cls_name}.txt"
        df = pd.read_csv(meta, sep=r"\s+")
        for row in df.to_dict("records"):
            data.append({"image_path": row["image_path"], "label_idx": mod.LABEL_TO_IDX[cls_name], "label": cls_name})

    y = np.array([d["label_idx"] for d in data])
    indices = np.arange(len(y))
    _, test_idx, _, _ = train_test_split(
        indices, y, test_size=0.2, stratify=y, random_state=42
    )

    samples = []
    for cls_name in mod.DEMOGPAIRS_CLASSES:
        cls_idx = mod.LABEL_TO_IDX[cls_name]
        candidates = sorted(i for i in test_idx if y[i] == cls_idx)
        chosen = candidates[0]
        samples.append(
            {
                "label": cls_name,
                "path": mod.V4_DIR / "dataset" / "demogpairs" / "images" / data[chosen]["image_path"],
            }
        )
    return samples


def wait_for_upload(page, img_path: Path) -> None:
    """Wait until the Gradio image preview actually shows the newly selected file."""
    prev_src = page.evaluate(
        """() => {
            const img = document.querySelector('[data-testid="image"] img');
            return img ? img.src : '';
        }"""
    )
    page.locator("input[type='file']").first.set_input_files(str(img_path))
    page.wait_for_function(
        """(prev) => {
            const img = document.querySelector('[data-testid="image"] img');
            return img && img.src && img.src !== prev;
        }""",
        arg=prev_src,
        timeout=30000,
    )
    time.sleep(0.4)


def expected_top_label(interface, img_path: Path) -> str | None:
    """Compute the expected top class directly from the app function, used to validate the UI result."""
    try:
        probs = interface.fn(str(img_path))
        return max(probs, key=probs.get)
    except Exception:
        return None


def capture_trials(page, interface, samples: list[dict]) -> list[dict]:
    trials = []
    for n, sample in enumerate(samples, start=1):
        expected = expected_top_label(interface, sample["path"])
        predicted = confidence = None
        for attempt in (1, 2):
            wait_for_upload(page, sample["path"])
            prev_text = page.locator('[data-testid="label"]').inner_text()
            page.get_by_role("button", name="Submit").click()
            page.wait_for_function(
                """(prev) => {
                    const el = document.querySelector('[data-testid="label"]');
                    if (!el) return false;
                    const text = el.innerText;
                    return text.includes('%') && text !== prev;
                }""",
                arg=prev_text,
                timeout=120000,
            )
            time.sleep(0.8)

            predicted = page.locator('[data-testid="label-output-value"]').inner_text().strip()
            top_conf = page.locator('[data-testid$="-confidence-set"]').first.inner_text().strip()
            confidence = top_conf.split()[-1]
            if expected is None or predicted == expected or attempt == 2:
                break
            print(f"  Percobaan {n}: UI={predicted} != expected={expected}, retrying...")
            time.sleep(1.0)

        img_box = page.locator('[data-testid="image"]').bounding_box()
        lbl_box = page.locator('[data-testid="label"]').bounding_box()
        margin = 10
        x0 = min(img_box["x"], lbl_box["x"]) - margin
        y0 = min(img_box["y"], lbl_box["y"]) - margin
        x1 = max(img_box["x"] + img_box["width"], lbl_box["x"] + lbl_box["width"]) + margin
        y1 = max(img_box["y"] + img_box["height"], lbl_box["y"] + lbl_box["height"]) + margin
        shot = page.screenshot(clip={"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0})
        trial_path = SS_DIR / f"SS-10_Percobaan_{n}_{sample['label']}.png"
        trial_path.write_bytes(shot)

        trials.append(
            {
                "n": n,
                "actual": sample["label"],
                "predicted": predicted,
                "confidence": confidence,
                "shot": shot,
                "path": trial_path,
            }
        )
        print(f"  Percobaan {n}: aktual={sample['label']} -> prediksi={predicted} ({confidence}) [{trial_path.name}]")
    return trials


def write_manifest(trials: list[dict]) -> None:
    """Write trial metadata so the SS-10 Word/PDF builder can caption each separate image."""
    manifest = [
        {
            "n": t["n"],
            "actual": t["actual"],
            "predicted": t["predicted"],
            "confidence": t["confidence"],
            "file": t["path"].name,
        }
        for t in trials
    ]
    (SS_DIR / "SS-10_Percobaan_hasil.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def compose_figure(trials: list[dict], out_path: Path) -> None:
    from io import BytesIO

    shots = [Image.open(BytesIO(t["shot"])).convert("RGB") for t in trials]
    cell_w = max(s.width for s in shots)
    cell_h = max(s.height for s in shots)

    f_title = ImageFont.truetype(FONT_BOLD, 46)
    f_sub = ImageFont.truetype(FONT_REG, 27)
    f_caption = ImageFont.truetype(FONT_BOLD, 26)
    f_note = ImageFont.truetype(FONT_REG, 24)

    pad = 30
    gap = 26
    caption_h = 44
    cols = 2
    rows = (len(trials) + cols - 1) // cols
    header_h = 150
    footer_h = 76
    cell_total_h = caption_h + cell_h

    width = pad * 2 + cols * cell_w + (cols - 1) * gap
    height = header_h + rows * cell_total_h + (rows - 1) * gap + footer_h + pad

    canvas = Image.new("RGB", (width, height), "#F8FAFC")
    draw = ImageDraw.Draw(canvas)

    draw.text((pad, 28), "Simulasi Uji Coba Prediksi Sistem (6 Percobaan, 1 Citra Uji per Kelas)", font=f_title, fill="#1F4E78")
    draw.text(
        (pad, 92),
        "Model fusi ViT-Emotion + ViT-Age (1.536-D) + SVM RBF (C=10, gamma='scale') pada antarmuka Gradio 2 fitur.",
        font=f_sub,
        fill="#4B5563",
    )

    for idx, (trial, shot) in enumerate(zip(trials, shots)):
        col = idx % cols
        row = idx // cols
        x = pad + col * (cell_w + gap)
        y = header_h + row * (cell_total_h + gap)

        correct = trial["predicted"] == trial["actual"]
        color = "#166534" if correct else "#B91C1C"
        mark = "BENAR" if correct else "SALAH"
        caption = (
            f"Percobaan {trial['n']}  |  Aktual: {trial['actual']}  ->  "
            f"Prediksi: {trial['predicted']} ({trial['confidence']})  [{mark}]"
        )
        draw.text((x + 4, y + 4), caption, font=f_caption, fill=color)

        draw.rectangle([x, y + caption_h, x + cell_w, y + caption_h + cell_h], fill="#FFFFFF", outline="#CBD5E1", width=2)
        canvas.paste(shot, (x, y + caption_h))

    note_y = height - pad - footer_h + 18
    draw.text(
        (pad, note_y),
        "Keterangan: setiap percobaan memakai satu citra uji (unseen) dari stratified split 80:20 (random_state=42), satu per kelas DemogPairs.",
        font=f_note,
        fill="#4B5563",
    )
    draw.text(
        (pad, note_y + 32),
        "Akurasi uji model pada 2.160 citra: 92,08% (1.989 benar). Sumber: 2_fitur/logbook/scripts/SS-09_Antarmuka_Sistem_Gradio_2_Fitur.py",
        font=f_note,
        fill="#4B5563",
    )

    canvas.save(out_path)
    print(f"Saved composite ({len(trials)} percobaan): {out_path}")


def main():
    mod = load_ss09_module()
    samples = select_test_samples(mod)
    for s in samples:
        print(f"Sample {s['label']}: {s['path'].name} ({s['path'].parent.name})")

    interface = mod.build_interface()
    _, local_url, _ = interface.launch(
        server_name="127.0.0.1",
        server_port=7867,
        prevent_thread_lock=True,
        show_error=True,
        theme="base",
    )

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=CHROME_EXE, headless=True)
            page = browser.new_page(viewport={"width": 1280, "height": 820}, device_scale_factor=1)
            page.goto(local_url, wait_until="networkidle")
            page.wait_for_selector("text=Pendekatan Multi-Domain Semantic Fusion", timeout=15000)

            trials = capture_trials(page, interface, samples)
            write_manifest(trials)
            compose_figure(trials, OUT_PNG)
            browser.close()
    finally:
        interface.close()


if __name__ == "__main__":
    main()
