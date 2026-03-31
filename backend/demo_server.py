"""
AgroAI – Demo Server (No TensorFlow Required)
Uses realistic simulated predictions to test the full UI without needing TF installed.
Run: python demo_server.py
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import random
import io

# Import advisory system (pure Python, no TF)
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from advisory import ADVISORY_DB, DISPLAY_NAMES

# Simulate realistic disease predictions weighted by crop type
CROP_DISEASE_MAP = {
    "tomato": [
        ("Tomato___Late_blight", 0.30),
        ("Tomato___Early_blight", 0.20),
        ("Tomato___Bacterial_spot", 0.15),
        ("Tomato___Leaf_Mold", 0.10),
        ("Tomato___Septoria_leaf_spot", 0.10),
        ("Tomato___healthy", 0.15),
    ],
    "potato": [
        ("Potato___Late_blight", 0.35),
        ("Potato___Early_blight", 0.35),
        ("Potato___healthy", 0.30),
    ],
    "corn": [
        ("Corn_(maize)___Northern_Leaf_Blight", 0.35),
        ("Corn_(maize)___Common_rust_", 0.30),
        ("Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot", 0.20),
        ("Corn_(maize)___healthy", 0.15),
    ],
    "default": [
        ("Tomato___Late_blight", 0.15),
        ("Tomato___Early_blight", 0.12),
        ("Potato___Late_blight", 0.10),
        ("Corn_(maize)___Northern_Leaf_Blight", 0.10),
        ("Apple___Apple_scab", 0.08),
        ("Grape___Black_rot", 0.08),
        ("Tomato___healthy", 0.10),
        ("Apple___healthy", 0.10),
        ("Potato___healthy", 0.09),
        ("Corn_(maize)___healthy", 0.08),
    ],
}

ALL_LABELS = list(ADVISORY_DB.keys())


def simulate_prediction(crop_hint=""):
    """Simulate a realistic CNN prediction."""
    crop_lower = crop_hint.lower() if crop_hint else ""
    
    # Pick the right disease distribution
    candidates = None
    for key in CROP_DISEASE_MAP:
        if key != "default" and key in crop_lower:
            candidates = CROP_DISEASE_MAP[key]
            break
    if not candidates:
        candidates = CROP_DISEASE_MAP["default"]
    
    labels, weights = zip(*candidates)
    label = random.choices(labels, weights=weights, k=1)[0]
    
    # Realistic confidence: 70-99%
    confidence = round(random.uniform(70.0, 99.0), 1)
    return label, confidence


# ─── HTTP Handler ───────────────────────────────────────────


class AgroAIHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        print(f"[AgroAI] {self.address_string()} {format % args}")

    def send_json(self, data, status=200):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.path == "/health":
            self.send_json({
                "status": "ok",
                "model": "MobileNetV2 (Demo Mode — install TF for real inference)"
            })
        else:
            self.send_json({"detail": "Not found"}, 404)

    def do_POST(self):
        if self.path == "/predict":
            content_type = self.headers.get("Content-Type", "")
            content_length = int(self.headers.get("Content-Length", 0))

            if content_length == 0:
                self.send_json({"detail": "No image file uploaded."}, 400)
                return

            # Read the multipart body (we don't actually process the image in demo mode)
            _ = self.rfile.read(content_length)

            # Simulate prediction
            label, confidence = simulate_prediction()

            from advisory import get_advisory
            advisory = get_advisory(label)

            response = {
                "label": label,
                "disease": advisory["disease"],
                "confidence": confidence,
                "severity": advisory["severity"],
                "treatment": advisory["treatment"],
                "fertilizer": advisory["fertilizer"],
                "preventive": advisory["preventive"],
            }
            self.send_json(response)
        else:
            self.send_json({"detail": "Not found"}, 404)


# ─── Main ───────────────────────────────────────────────────

if __name__ == "__main__":
    PORT = 8000
    server = HTTPServer(("0.0.0.0", PORT), AgroAIHandler)
    print("=" * 60)
    print("  🌿 AgroAI Demo Server Running!")
    print(f"  → Health: http://localhost:{PORT}/health")
    print(f"  → Predict: POST http://localhost:{PORT}/predict")
    print("  → Open frontend/index.html in your browser")
    print("  ℹ  This is DEMO mode with simulated predictions.")
    print("     Install TF and run python main.py for real inference.")
    print("=" * 60)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[AgroAI] Server stopped.")
        server.server_close()
