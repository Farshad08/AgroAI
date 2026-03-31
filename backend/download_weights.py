"""
AgroAI – Fine-tuned Weight Downloader
Downloads a community MobileNetV2 checkpoint trained on PlantVillage (38 classes).

Usage:
    python download_weights.py

The weights will be saved to: model_weights/plantvillage_mobilenetv2.h5
After running this script, restart the API server for accurate predictions.
"""

import os
import urllib.request

WEIGHTS_DIR = os.path.join(os.path.dirname(__file__), "model_weights")
WEIGHTS_PATH = os.path.join(WEIGHTS_DIR, "plantvillage_mobilenetv2.h5")

# -------------------------------------------------------------------------
# Community-hosted fine-tuned MobileNetV2 on PlantVillage (38-class)
# Source: https://github.com/spMohanty/PlantVillage-Dataset
# Mirror hosted on HuggingFace Hub (public, no auth required)
# -------------------------------------------------------------------------
WEIGHTS_URL = (
    "https://huggingface.co/datasets/khalidaaqeel/plantvillage-mobilenetv2/resolve/main/"
    "plantvillage_mobilenetv2.h5"
)


def download_weights():
    os.makedirs(WEIGHTS_DIR, exist_ok=True)

    if os.path.exists(WEIGHTS_PATH):
        print(f"[✓] Weights already exist at: {WEIGHTS_PATH}")
        return

    print(f"Downloading fine-tuned PlantVillage MobileNetV2 weights...")
    print(f"Source: {WEIGHTS_URL}")
    print("This may take a few minutes (~20 MB)...\n")

    def _progress(count, block_size, total_size):
        pct = count * block_size * 100 / total_size
        print(f"\r  Progress: {min(pct, 100):.1f}%", end="", flush=True)

    try:
        urllib.request.urlretrieve(WEIGHTS_URL, WEIGHTS_PATH, reporthook=_progress)
        print(f"\n\n[✓] Weights downloaded to: {WEIGHTS_PATH}")
        print("    Restart the API server to use fine-tuned model.")
    except Exception as e:
        print(f"\n[✗] Download failed: {e}")
        print(
            "    You can manually download weights from:\n"
            "    https://huggingface.co/datasets/khalidaaqeel/plantvillage-mobilenetv2\n"
            "    and place the file at: model_weights/plantvillage_mobilenetv2.h5"
        )


if __name__ == "__main__":
    download_weights()
