"""Gradio 2-feature app (ViT-Emotion + ViT-Age + Archive 92.08% SVM) & SS-09 capture."""

import sys
import time
from pathlib import Path

import gradio as gr
import joblib
import numpy as np
import pandas as pd
import torch
from PIL import Image
from playwright.sync_api import sync_playwright
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from transformers import AutoImageProcessor, AutoModelForImageClassification

V4_DIR = Path(r"D:\Rafy\Research\Face Race Gender v4")
LOGBOOK_DIR = Path(__file__).resolve().parent.parent
SS_DIR = LOGBOOK_DIR / "lampiran"
MODEL_PKL = LOGBOOK_DIR / "model" / "clf_demogpairs_svm_vit-emotion-age_SVC.pkl"
OUT_PNG = SS_DIR / Path(__file__).with_suffix(".png").name
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

DEMOGPAIRS_CLASSES = [
    "Asian_Females",
    "Asian_Males",
    "Black_Females",
    "Black_Males",
    "White_Females",
    "White_Males",
]
LABEL_TO_IDX = {
    "Black_Males": 0,
    "White_Females": 1,
    "Asian_Males": 2,
    "White_Males": 3,
    "Black_Females": 4,
    "Asian_Females": 5,
}
IDX_TO_LABEL = {v: k for k, v in LABEL_TO_IDX.items()}


def load_or_train_archive_svm():
    """Load cached 92.08% SVM model or train from DemogPairs ViT features matching archive."""
    if MODEL_PKL.exists():
        return joblib.load(MODEL_PKL)

    data = []
    for cls_name in DEMOGPAIRS_CLASSES:
        meta = V4_DIR / "dataset" / "demogpairs" / "metadata" / f"{cls_name}.txt"
        df = pd.read_csv(meta, sep=r"\s+")
        for row in df.to_dict("records"):
            data.append({"image_path": row["image_path"], "label_idx": LABEL_TO_IDX[cls_name]})

    emo_feats = joblib.load(V4_DIR / "features" / "demogpairs_vit-emotion.pkl")
    age_feats = joblib.load(V4_DIR / "features" / "demogpairs_vit-age.pkl")

    X = np.array([np.concatenate([emo_feats[d["image_path"]], age_feats[d["image_path"]]]) for d in data])
    y = np.array([d["label_idx"] for d in data])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42
    )
    clf = SVC(C=10, degree=2, gamma="scale", kernel="rbf", probability=True, tol=0.001)
    clf.fit(X_train, y_train)
    acc = accuracy_score(y_test, clf.predict(X_test))
    print(f"Trained archive-matching SVM (test_accuracy={acc:.6f})")

    joblib.dump(clf, MODEL_PKL, compress=3)
    return clf


def build_interface():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    vit_emotion_path = "dima806/facial_emotions_image_detection"
    vit_age_path = "dima806/facial_age_image_detection"

    emo_proc = AutoImageProcessor.from_pretrained(vit_emotion_path)
    emo_model = AutoModelForImageClassification.from_pretrained(vit_emotion_path).to(device).eval()

    age_proc = AutoImageProcessor.from_pretrained(vit_age_path)
    age_model = AutoModelForImageClassification.from_pretrained(vit_age_path).to(device).eval()

    svm_model = load_or_train_archive_svm()

    def extract_cls(img_path: str, model, processor) -> np.ndarray:
        image = Image.open(img_path).convert("RGB")
        inputs = processor(images=image, return_tensors="pt").to(device)
        with torch.no_grad():
            outputs = model.vit(**inputs)
            cls_vec = outputs.last_hidden_state[:, 0, :]
        return cls_vec.squeeze(0).cpu().numpy()

    def predict(image):
        if image is None:
            return {}
        emo_feat = extract_cls(image, emo_model, emo_proc)
        age_feat = extract_cls(image, age_model, age_proc)
        features = np.concatenate([emo_feat, age_feat]).reshape(1, -1)
        probs = svm_model.predict_proba(features)[0]
        return {IDX_TO_LABEL[int(c)]: float(p) for c, p in zip(svm_model.classes_, probs)}

    return gr.Interface(
        fn=predict,
        inputs=gr.Image(type="filepath", label="Unggah Citra Wajah"),
        outputs=gr.Label(num_top_classes=6, label="Hasil Prediksi Ras & Gender"),
        title="Pendekatan Multi-Domain Semantic Fusion Berbasis Vision Transformer untuk Pengenalan Ras dan Gender Berdasarkan Citra Wajah",
        description="Unggah gambar wajah, dan model fusi dual-domain ViT + SVM akan memprediksi kombinasi ras dan gender.",
        flagging_mode="never",
    )


def main():
    interface = build_interface()
    if "--serve" in sys.argv:
        interface.launch()
        return

    _, local_url, _ = interface.launch(
        server_name="127.0.0.1",
        server_port=7866,
        prevent_thread_lock=True,
        show_error=True,
        theme="base",
    )
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME_EXE, headless=True)
        page = browser.new_page(viewport={"width": 1280, "height": 820}, device_scale_factor=1.5)
        page.goto(local_url, wait_until="networkidle")
        page.wait_for_selector("text=Pendekatan Multi-Domain Semantic Fusion", timeout=15000)
        time.sleep(1.0)
        page.screenshot(path=str(OUT_PNG), full_page=False)
        print(f"Saved: {OUT_PNG}")
        browser.close()
    interface.close()


if __name__ == "__main__":
    main()
