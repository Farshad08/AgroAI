"""
AgroAI – FastAPI Backend
POST /predict → accepts image → returns disease prediction + advisory
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn

from model import predict
from advisory import get_advisory

app = FastAPI(
    title="AgroAI API",
    description="Real-time crop disease detection powered by MobileNetV2",
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# CORS – allow frontend to connect (any origin in dev; restrict in prod)
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.get("/health")
async def health_check():
    """Quick liveness probe."""
    return {"status": "ok", "model": "MobileNetV2 (PlantVillage)"}


@app.post("/predict")
async def predict_disease(file: UploadFile = File(...)):
    """
    Accepts a leaf/crop image and returns:
    - disease name
    - confidence score (%)
    - severity level (None / Low / Medium / High)
    - advisory (treatment, fertilizer, preventive)
    """
    # Validate file type
    if file.content_type not in ("image/jpeg", "image/png", "image/webp", "image/jpg"):
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {file.content_type}. Please upload a JPG or PNG image.",
        )

    image_bytes = await file.read()
    if len(image_bytes) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    try:
        result = predict(image_bytes)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Model inference failed: {str(e)}")

    label = result["label"]
    confidence = result["confidence"]
    advisory = get_advisory(label)

    return JSONResponse(
        content={
            "label": label,
            "disease": advisory["disease"],
            "confidence": confidence,
            "severity": advisory["severity"],
            "treatment": advisory["treatment"],
            "fertilizer": advisory["fertilizer"],
            "preventive": advisory["preventive"],
        }
    )


# ---------------------------------------------------------------------------
# Dev entrypoint
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
