"""
AgroAI Model Module
Loads MobileNetV2 and runs inference for PlantVillage 38-class disease detection.
"""

import os
import numpy as np
from PIL import Image
import io

# ---------------------------------------------------------------------------
# PlantVillage 38-class label list (official order matching dataset indexing)
# ---------------------------------------------------------------------------
CLASS_LABELS = [
    "Apple___Apple_scab",
    "Apple___Black_rot",
    "Apple___Cedar_apple_rust",
    "Apple___healthy",
    "Blueberry___healthy",
    "Cherry_(including_sour)___Powdery_mildew",
    "Cherry_(including_sour)___healthy",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",
    "Corn_(maize)___Common_rust_",
    "Corn_(maize)___Northern_Leaf_Blight",
    "Corn_(maize)___healthy",
    "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
    "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)",
    "Peach___Bacterial_spot",
    "Peach___healthy",
    "Pepper,_bell___Bacterial_spot",
    "Pepper,_bell___healthy",
    "Potato___Early_blight",
    "Potato___Late_blight",
    "Potato___healthy",
    "Raspberry___healthy",
    "Soybean___healthy",
    "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch",
    "Strawberry___healthy",
    "Tomato___Bacterial_spot",
    "Tomato___Early_blight",
    "Tomato___Late_blight",
    "Tomato___Leaf_Mold",
    "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite",
    "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
    "Tomato___Tomato_mosaic_virus",
    "Tomato___healthy",
]

NUM_CLASSES = len(CLASS_LABELS)  # 38
IMG_SIZE = (224, 224)

# Path to optional fine-tuned weights file
WEIGHTS_PATH = os.path.join(os.path.dirname(__file__), "model_weights", "plantvillage_mobilenetv2.h5")

_model = None  # Lazy-loaded singleton


def _build_model():
    """Build MobileNetV2 with a custom 38-class classification head."""
    import tensorflow as tf

    base = tf.keras.applications.MobileNetV2(
        input_shape=(*IMG_SIZE, 3),
        include_top=False,
        weights="imagenet",
    )
    base.trainable = False  # Freeze backbone for inference speed

    inputs = tf.keras.Input(shape=(*IMG_SIZE, 3))
    x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs)
    x = base(x, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dropout(0.2)(x)
    outputs = tf.keras.layers.Dense(NUM_CLASSES, activation="softmax")(x)

    model = tf.keras.Model(inputs, outputs)
    return model


def load_model():
    """Load model once and cache in module-level singleton."""
    global _model
    if _model is not None:
        return _model

    print("[AgroAI] Initializing MobileNetV2 model...")
    _model = _build_model()

    if os.path.exists(WEIGHTS_PATH):
        print(f"[AgroAI] Loading fine-tuned PlantVillage weights from: {WEIGHTS_PATH}")
        _model.load_weights(WEIGHTS_PATH)
    else:
        print(
            "[AgroAI] Fine-tuned weights not found. Running with ImageNet backbone only.\n"
            "         → For accurate results, download weights via: python download_weights.py"
        )

    print("[AgroAI] Model ready.")
    return _model


def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """Convert raw image bytes to a model-ready numpy array."""
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize(IMG_SIZE, Image.LANCZOS)
    arr = np.array(img, dtype=np.float32)
    return np.expand_dims(arr, axis=0)  # Shape: (1, 224, 224, 3)


def predict(image_bytes: bytes) -> dict:
    """
    Run inference on raw image bytes.

    Returns:
        {
            "label": str,          # PlantVillage class label
            "confidence": float,   # 0–100
        }
    """
    model = load_model()
    tensor = preprocess_image(image_bytes)
    predictions = model.predict(tensor, verbose=0)[0]  # Shape: (38,)

    top_idx = int(np.argmax(predictions))
    confidence = float(predictions[top_idx]) * 100.0

    return {
        "label": CLASS_LABELS[top_idx],
        "confidence": round(confidence, 2),
    }
