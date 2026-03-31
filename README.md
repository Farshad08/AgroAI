# AgroAI – Real-Time Crop Disease Detection & Smart Farming Assistant

> AI-powered crop disease detection using MobileNetV2 trained on the PlantVillage dataset, with a smart farming advisory system and multilingual support (English + Malayalam).

---

## 📁 Project Structure

```
agri_market/
├── backend/
│   ├── main.py              # FastAPI app (POST /predict, GET /health)
│   ├── model.py             # MobileNetV2 loader & inference
│   ├── advisory.py          # Rule-based disease → treatment mapping (38 classes)
│   ├── download_weights.py  # Downloads fine-tuned PlantVillage weights
│   ├── requirements.txt
│   └── model_weights/       # Place .h5 weights here (auto-created)
├── frontend/
│   ├── index.html           # Main UI
│   ├── style.css            # Dark glassmorphism theme
│   └── app.js               # Upload, API call, multilingual logic
├── Dockerfile
└── README.md
```

---

## 🚀 Quick Start (Local)

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# (Optional but recommended) Download fine-tuned PlantVillage weights
python download_weights.py

# Start the API server
python main.py
# OR:
uvicorn main:app --reload --port 8000
```

The API will be available at: **http://localhost:8000**

API Docs (Swagger): **http://localhost:8000/docs**

### 2. Frontend

Simply open `frontend/index.html` in your browser.

> **Tip**: Use VS Code Live Server extension for the best experience.

---

## 🤖 AI Model

| Property | Value |
|----------|-------|
| Architecture | MobileNetV2 |
| Dataset | PlantVillage (38 classes, 14 crop types) |
| Input size | 224 × 224 px |
| Backbone weights | ImageNet (pre-trained) |
| Head | GlobalAvgPool → Dropout(0.2) → Dense(38, softmax) |

### Getting Better Predictions

Run `python download_weights.py` to download community fine-tuned PlantVillage weights (~20 MB). Without these weights, the model uses ImageNet backbone features only.

For training your own:
1. Download PlantVillage dataset from [Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease)
2. Run training with ~20 epochs, batch size 32, Adam optimizer, lr=1e-4

---

## 🌿 Supported Diseases (38 Classes)

| Crop | Diseases |
|------|----------|
| Apple | Scab, Black Rot, Cedar Apple Rust |
| Corn | Gray Leaf Spot, Common Rust, Northern Leaf Blight |
| Tomato | Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria, Spider Mites, Target Spot, TYLCV, Mosaic Virus |
| Potato | Early Blight, Late Blight |
| Grape | Black Rot, Esca, Leaf Blight |
| + 9 more crops | All with healthy class |

---

## 🌐 API Reference

### `GET /health`
```json
{ "status": "ok", "model": "MobileNetV2 (PlantVillage)" }
```

### `POST /predict`
**Body**: `multipart/form-data`, field: `file` (JPG/PNG)

**Response**:
```json
{
  "label": "Tomato___Late_blight",
  "disease": "Tomato – Late blight",
  "confidence": 94.7,
  "severity": "High",
  "treatment": ["Apply metalaxyl fungicide immediately.", "..."],
  "fertilizer": "Reduce nitrogen; foliar potassium to boost resistance.",
  "preventive": ["Plant late blight-resistant varieties.", "..."]
}
```

**Test with curl**:
```bash
curl -X POST http://localhost:8000/predict \
  -F "file=@leaf.jpg"
```

---

## 🌍 Extra Feature: Multilingual Support

Click the **🌐 EN** button in the navbar to toggle all UI text between **English** and **Malayalam** (മലയാളം). All labels, instructions, advisory text, and error messages are available in both languages.

---

## ☁️ Deployment

### Docker

```bash
# Build image
docker build -t agroai-backend ./backend

# Run container
docker run -p 8000:8000 agroai-backend
```

See `Dockerfile` for details.

### Cloud Platforms

| Platform | Steps |
|----------|-------|
| **Railway** | Connect GitHub repo → set root to `backend/` → Railway auto-detects FastAPI |
| **Render** | New Web Service → set start command: `uvicorn main:app --host 0.0.0.0 --port 10000` |
| **Heroku** | Add `Procfile`: `web: uvicorn main:app --host 0.0.0.0 --port $PORT` |

For the frontend, deploy `frontend/` to:
- **Netlify**: drag & drop the `frontend/` folder
- **GitHub Pages**: enable Pages on the repo
- Update `API_BASE` in `app.js` to your deployed backend URL

---

## 📋 Requirements

- Python 3.9+
- ~500 MB disk (for TensorFlow + model weights)
- Modern browser (Chrome, Firefox, Edge, Safari)

---

## ⚠️ Notes

- `tensorflow-cpu` is used by default. For GPU support, replace with `tensorflow` in `requirements.txt`.
- The model runs on PlantVillage controlled images; real-field images may have lower confidence.
- CORS is open (`*`) in dev mode – restrict to your frontend domain in production.
