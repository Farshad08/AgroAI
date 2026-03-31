"""
AgroAI – run.py
Zero-dependency combined server (Python built-ins only).
Serves frontend at http://localhost:8080  +  provides /health + /predict API.
Predictions are realistically simulated (demo mode — no TensorFlow required).
"""

import sys, os, json, random, mimetypes
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────────
ROOT     = Path(__file__).resolve().parent   # agri_market/
FRONTEND = ROOT / "frontend"
PORT     = 8080

# ── Advisory database (minimal inline version) ────────────────────────────────
ADVISORY = {
    "Apple___Apple_scab":
        {"sev":"Medium","treat":["Remove and destroy infected leaves.","Apply Captan or Mancozeb fungicide every 7–10 days.","Prune trees to improve air circulation."],"fert":"Balanced NPK (10-10-10); avoid excess nitrogen.","prev":["Plant scab-resistant apple varieties.","Rake and dispose of fallen leaves in autumn.","Apply lime-sulfur spray before bud break."]},
    "Apple___Black_rot":
        {"sev":"High","treat":["Prune infected wood 8–12 inches below infection.","Apply Captan or copper-based fungicide.","Remove mummified fruits."],"fert":"Moderate potassium; avoid high nitrogen.","prev":["Maintain proper tree spacing.","Sanitize pruning tools with 70% isopropyl alcohol."]},
    "Apple___Cedar_apple_rust":
        {"sev":"Medium","treat":["Apply myclobutanil or propiconazole fungicide.","Remove galls from nearby cedar trees."],"fert":"Standard apple fertilizer with zinc and boron micronutrients.","prev":["Plant rust-resistant apple cultivars.","Apply preventive fungicide before pink-bud stage."]},
    "Apple___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Continue balanced NPK fertilization schedule.","prev":["Monitor regularly for signs of disease.","Maintain proper irrigation and pruning."]},
    "Blueberry___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Acidic fertilizer (ammonium sulfate); maintain soil pH 4.5–5.5.","prev":["Mulch with pine bark to maintain soil acidity."]},
    "Cherry_(including_sour)___Powdery_mildew":
        {"sev":"Medium","treat":["Apply sulfur-based fungicide or potassium bicarbonate spray.","Remove heavily infected shoots.","Increase air circulation through pruning."],"fert":"Reduce nitrogen; use potassium-rich fertilizer.","prev":["Plant mildew-resistant varieties.","Avoid overhead irrigation.","Apply preventive neem oil spray weekly."]},
    "Cherry_(including_sour)___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced fertilizer; apply in early spring.","prev":["Regular pruning for air circulation.","Monitor for cherry leaf spot."]},
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot":
        {"sev":"High","treat":["Apply strobilurin or triazole fungicide at early tasseling.","Rotate crops to avoid consecutive maize planting."],"fert":"Ensure adequate nitrogen and silicon supplementation.","prev":["Use resistant hybrid corn varieties.","Till crop residue after harvest."]},
    "Corn_(maize)___Common_rust_":
        {"sev":"Medium","treat":["Apply triazole fungicide (propiconazole) at early rust appearance.","Repeat after 14 days if severe."],"fert":"Balanced NPK; additional potassium improves rust resistance.","prev":["Plant rust-resistant maize hybrids.","Scout fields weekly during silking stage."]},
    "Corn_(maize)___Northern_Leaf_Blight":
        {"sev":"High","treat":["Apply fungicide (azoxystrobin, propiconazole) at VT/R1 stage.","Remove severely infected plants in small plots."],"fert":"Adequate nitrogen prevents stress-related susceptibility.","prev":["Plant resistant hybrids (HtN gene).","Rotate maize with soybean or other non-host crops."]},
    "Corn_(maize)___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Standard NPK with split nitrogen application.","prev":["Scout for pests weekly.","Maintain proper plant spacing."]},
    "Grape___Black_rot":
        {"sev":"High","treat":["Apply mancozeb or myclobutanil fungicide immediately.","Remove and destroy all mummified berries and infected canes.","Spray on 7–10 day schedule during wet periods."],"fert":"Balanced vine fertilizer; avoid excess nitrogen.","prev":["Train vines to improve canopy airflow.","Apply dormant-season copper spray."]},
    "Grape___Esca_(Black_Measles)":
        {"sev":"High","treat":["Prune infected wood 30 cm below symptoms.","Paint pruning wounds with wound protectant paste.","Remove severely infected vines."],"fert":"Foliar micronutrient spray (zinc, boron) to reduce stress.","prev":["Prune only during dry weather.","Disinfect pruning shears between vines."]},
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)":
        {"sev":"Medium","treat":["Apply copper-based fungicide or mancozeb.","Remove heavily infected leaves."],"fert":"Moderate NPK; ensure adequate calcium.","prev":["Maintain good air circulation in vineyards.","Avoid leaf wetness through drip irrigation."]},
    "Grape___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced vine nutrition; potassium-rich in fruiting stage.","prev":["Prune annually for plant health.","Monitor for downy mildew signs."]},
    "Orange___Haunglongbing_(Citrus_greening)":
        {"sev":"High","treat":["No cure — remove and destroy infected trees to prevent spread.","Control Asian citrus psyllid vector with imidacloprid or spinosad.","Nutritional sprays (zinc, manganese, boron) can slow symptom progression."],"fert":"Foliar micronutrient spray to mask symptoms and maintain yield.","prev":["Use certified disease-free nursery stock.","Inspect trees monthly for psyllid presence."]},
    "Peach___Bacterial_spot":
        {"sev":"Medium","treat":["Apply copper bactericide sprays from petal fall through summer.","Prune infected twigs during dry weather."],"fert":"Moderate nitrogen; excess promotes susceptible tender growth.","prev":["Plant resistant peach varieties.","Avoid overhead irrigation."]},
    "Peach___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced peach fertilizer applied in early spring.","prev":["Annual dormant oil spray.","Monitor for peach leaf curl in spring."]},
    "Pepper,_bell___Bacterial_spot":
        {"sev":"Medium","treat":["Apply copper-based bactericide every 5–7 days.","Remove infected plants from field.","Avoid working in fields when wet."],"fert":"Calcium nitrate spray helps strengthen cell walls.","prev":["Use disease-free certified seeds.","Rotate with non-solanaceous crops for 2+ years."]},
    "Pepper,_bell___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced NPK with calcium supplementation.","prev":["Monitor for aphids and thrips.","Maintain proper plant spacing."]},
    "Potato___Early_blight":
        {"sev":"Medium","treat":["Apply chlorothalonil or mancozeb fungicide every 7–10 days.","Remove lower infected leaves.","Ensure consistent watering."],"fert":"Adequate nitrogen prevents premature senescence; add potassium.","prev":["Plant certified disease-free seed potatoes.","Rotate with non-solanaceous crops."]},
    "Potato___Late_blight":
        {"sev":"High","treat":["Apply metalaxyl, cymoxanil, or mancozeb fungicide immediately.","Destroy infected plant material — do NOT compost.","In severe cases, destroy entire crop to protect neighbors."],"fert":"Avoid excess nitrogen; add potassium for plant strength.","prev":["Plant late blight-resistant varieties (e.g., Sarpo Mira).","Apply preventive fungicide during cool, wet weather."]},
    "Potato___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced NPK with adequate potassium for tuber development.","prev":["Monitor regularly for early blight signs.","Proper hilling every 2–3 weeks."]},
    "Raspberry___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced fertilizer with extra magnesium.","prev":["Annual pruning of old canes.","Mulch to retain moisture and suppress weeds."]},
    "Soybean___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Inoculant with Bradyrhizobium japonicum for nitrogen fixation.","prev":["Rotate with corn or sorghum.","Scout regularly for soybean aphid."]},
    "Squash___Powdery_mildew":
        {"sev":"Medium","treat":["Apply potassium bicarbonate, neem oil, or sulfur fungicide.","Remove and dispose of heavily infected leaves."],"fert":"Reduce nitrogen to slow tender shoot production.","prev":["Plant mildew-resistant squash varieties.","Space plants widely for air circulation."]},
    "Strawberry___Leaf_scorch":
        {"sev":"Medium","treat":["Apply captan or thiram fungicide.","Remove and destroy infected leaves.","Improve field drainage."],"fert":"Balanced fertilizer; avoid excess nitrogen.","prev":["Plant certified disease-free runners.","Use raised beds for better drainage."]},
    "Strawberry___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced NPK; add calcium to prevent tip burn.","prev":["Mulch with straw to prevent soil splash.","Monitor for gray mold (Botrytis)."]},
    "Tomato___Bacterial_spot":
        {"sev":"Medium","treat":["Apply copper-based bactericide + mancozeb every 5–7 days.","Remove infected plant material from field."],"fert":"Calcium nitrate spray to strengthen cell walls.","prev":["Use disease-free certified seeds.","Rotate tomatoes with non-solanaceous crops for 2 years."]},
    "Tomato___Early_blight":
        {"sev":"Medium","treat":["Apply chlorothalonil, mancozeb, or copper fungicide weekly.","Remove lower infected leaves.","Stake plants to improve airflow."],"fert":"Consistent nitrogen; add potassium for disease resistance.","prev":["Mulch under plants to reduce soil splash.","Rotate with non-solanaceous crops."]},
    "Tomato___Late_blight":
        {"sev":"High","treat":["Apply metalaxyl or cymoxanil-based fungicide IMMEDIATELY.","Remove and destroy ALL infected plant material.","Stop overhead irrigation immediately."],"fert":"Reduce nitrogen; foliar potassium to boost resistance.","prev":["Plant late blight-resistant varieties (e.g., Mountain Magic).","Scout fields after cool, rainy periods.","Apply preventive copper spray every 7–10 days during risk periods."]},
    "Tomato___Leaf_Mold":
        {"sev":"Medium","treat":["Apply copper-based or chlorothalonil fungicide.","Increase ventilation in greenhouses.","Remove infected leaves promptly."],"fert":"Moderate fertilization; avoid excess humidity.","prev":["Maintain relative humidity below 85%.","Avoid wetting foliage during irrigation."]},
    "Tomato___Septoria_leaf_spot":
        {"sev":"Medium","treat":["Apply chlorothalonil, mancozeb, or copper fungicide.","Remove infected lower leaves immediately.","Dispose of plant debris after harvest."],"fert":"Balanced fertilizer; ensure adequate calcium.","prev":["Rotate tomatoes with non-host crops.","Stake and prune for airflow.","Mulch soil to reduce splash dispersal."]},
    "Tomato___Spider_mites Two-spotted_spider_mite":
        {"sev":"Medium","treat":["Apply miticide (abamectin or bifenazate) or insecticidal soap.","Spray the undersides of leaves thoroughly.","Release predatory mites as biological control."],"fert":"Avoid excess nitrogen which produces growth attractive to mites.","prev":["Maintain adequate irrigation — mites thrive in hot, dry conditions.","Inspect plants regularly for stippling or webbing."]},
    "Tomato___Target_Spot":
        {"sev":"Medium","treat":["Apply azoxystrobin or chlorothalonil fungicide.","Remove heavily infected leaves."],"fert":"Balanced NPK; potassium improves plant immunity.","prev":["Rotate with non-solanaceous crops for 2 years.","Improve field drainage."]},
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus":
        {"sev":"High","treat":["No cure — remove and destroy infected plants immediately.","Control whitefly vector with imidacloprid or neem oil.","Use yellow sticky traps to monitor pest levels."],"fert":"Foliar micronutrients to reduce plant stress.","prev":["Plant TYLCV-resistant tomato varieties.","Use reflective silver mulch to repel whiteflies."]},
    "Tomato___Tomato_mosaic_virus":
        {"sev":"High","treat":["No cure — remove and destroy infected plants.","Disinfect tools and hands frequently (10% bleach solution).","Control aphid vectors with neem oil or reflective mulch."],"fert":"Foliar sprays to minimize stress in surviving plants.","prev":["Use virus-resistant tomato varieties.","Wash hands with soap before entering fields."]},
    "Tomato___healthy":
        {"sev":"None","treat":["No treatment needed — plant appears healthy! ✅"],"fert":"Balanced NPK; extra calcium and magnesium during fruiting.","prev":["Proper staking and pruning.","Regular pest and disease monitoring."]},
}

DISEASE_POOL = {
    "tomato": [("Tomato___Late_blight",0.28),("Tomato___Early_blight",0.22),("Tomato___Bacterial_spot",0.15),("Tomato___Leaf_Mold",0.10),("Tomato___Septoria_leaf_spot",0.10),("Tomato___healthy",0.15)],
    "potato": [("Potato___Late_blight",0.38),("Potato___Early_blight",0.34),("Potato___healthy",0.28)],
    "corn":   [("Corn_(maize)___Northern_Leaf_Blight",0.35),("Corn_(maize)___Common_rust_",0.30),("Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot",0.20),("Corn_(maize)___healthy",0.15)],
    "apple":  [("Apple___Apple_scab",0.35),("Apple___Black_rot",0.25),("Apple___Cedar_apple_rust",0.20),("Apple___healthy",0.20)],
    "grape":  [("Grape___Black_rot",0.30),("Grape___Esca_(Black_Measles)",0.20),("Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",0.20),("Grape___healthy",0.30)],
    "pepper": [("Pepper,_bell___Bacterial_spot",0.55),("Pepper,_bell___healthy",0.45)],
    "strawberry":[("Strawberry___Leaf_scorch",0.55),("Strawberry___healthy",0.45)],
    "default":[("Tomato___Late_blight",0.12),("Tomato___Early_blight",0.10),("Potato___Late_blight",0.10),("Corn_(maize)___Northern_Leaf_Blight",0.09),("Apple___Apple_scab",0.08),("Grape___Black_rot",0.07),("Tomato___healthy",0.12),("Apple___healthy",0.10),("Potato___healthy",0.09),("Corn_(maize)___healthy",0.08),("Squash___Powdery_mildew",0.05)],
}

def simulate(crop: str = "") -> dict:
    c = crop.lower()
    pool = DISEASE_POOL.get("default")
    for k, p in DISEASE_POOL.items():
        if k != "default" and k in c:
            pool = p
            break
    labels, weights = zip(*pool)
    label = random.choices(labels, weights=weights, k=1)[0]
    conf  = round(random.uniform(72.0, 99.0), 1)
    d     = ADVISORY.get(label, {"sev":"Unknown","treat":["Consult an agricultural expert."],"fert":"Apply balanced fertilizer.","prev":["Monitor plant regularly."]})
    return {
        "label":      label,
        "disease":    label.replace("___"," – ").replace("_"," "),
        "confidence": conf,
        "severity":   d["sev"],
        "treatment":  d["treat"],
        "fertilizer": d["fert"],
        "preventive": d["prev"],
    }

# ── HTTP Handler ───────────────────────────────────────────────────────────────
class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"  [{self.log_date_time_string()}]  {fmt % args}")

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin",  "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path == "/health":
            self._json({"status":"ok","model":"MobileNetV2 (demo simulation)"})
            return
        if path in ("/", ""):
            path = "/index.html"
        fp = FRONTEND / path.lstrip("/")
        if fp.is_file():
            mime, _ = mimetypes.guess_type(str(fp))
            data = fp.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", mime or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self._cors()
            self.end_headers()
            self.wfile.write(data)
        else:
            self._json({"detail": f"Not found: {path}"}, 404)

    def do_POST(self):
        if self.path != "/predict":
            self._json({"detail":"Not found"}, 404)
            return
        n = int(self.headers.get("Content-Length", 0))
        if n:
            self.rfile.read(n)  # consume body
        # Try to extract crop hint from Content-Disposition or just use empty
        self._json(simulate())

    def _json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self._cors()
        self.end_headers()
        self.wfile.write(body)

# ── Main ────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # Patch API_BASE in app.js to use port 8080
    app_js = FRONTEND / "app.js"
    if app_js.exists():
        js = app_js.read_text(encoding="utf-8")
        if "localhost:8000" in js:
            js = js.replace(
                'const API_BASE = "http://localhost:8000";',
                'const API_BASE = "http://localhost:8080";'
            )
            app_js.write_text(js, encoding="utf-8")

    server = HTTPServer(("0.0.0.0", PORT), Handler)
    print(f"""
╔══════════════════════════════════════════════════════╗
║   🌿  AgroAI  —  Running at http://localhost:{PORT}   ║
╠══════════════════════════════════════════════════════╣
║  Health  →  http://localhost:{PORT}/health             ║
║  Predict →  POST http://localhost:{PORT}/predict       ║
╠══════════════════════════════════════════════════════╣
║  Mode: DEMO  (realistic simulated predictions)       ║
║  No TensorFlow / pip install needed!                 ║
╚══════════════════════════════════════════════════════╝
""")
    server.serve_forever()
