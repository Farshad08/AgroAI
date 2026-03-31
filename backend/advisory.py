"""
Rule-based advisory system for AgroAI.
Maps PlantVillage 38-class labels → treatment, fertilizer, preventive measures, severity.
"""

ADVISORY_DB = {
    "Apple___Apple_scab": {
        "severity": "Medium",
        "treatment": [
            "Remove and destroy infected leaves immediately.",
            "Apply fungicide (Captan or Mancozeb) every 7–10 days during wet weather.",
            "Prune trees to improve air circulation.",
        ],
        "fertilizer": "Balanced NPK (10-10-10); avoid excessive nitrogen which promotes susceptible growth.",
        "preventive": [
            "Plant scab-resistant apple varieties.",
            "Rake and dispose of fallen leaves in autumn.",
            "Apply lime-sulfur spray before bud break.",
        ],
    },
    "Apple___Black_rot": {
        "severity": "High",
        "treatment": [
            "Prune out dead or diseased wood 8–12 inches below infection.",
            "Apply Captan or copper-based fungicide.",
            "Remove mummified fruits from the tree.",
        ],
        "fertilizer": "Moderate potassium to strengthen cell walls; avoid high nitrogen.",
        "preventive": [
            "Maintain proper tree spacing for air flow.",
            "Sanitize pruning tools with 70% isopropyl alcohol.",
            "Monitor and control fire blight simultaneously.",
        ],
    },
    "Apple___Cedar_apple_rust": {
        "severity": "Medium",
        "treatment": [
            "Apply myclobutanil or propiconazole fungicide at early infection stage.",
            "Remove galls from nearby cedar/juniper trees.",
        ],
        "fertilizer": "Standard apple fertilizer with micronutrients (zinc, boron).",
        "preventive": [
            "Plant rust-resistant apple cultivars.",
            "Remove eastern red cedars within 1-mile radius if possible.",
            "Apply preventive fungicide before pink bud stage.",
        ],
    },
    "Apple___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Continue balanced NPK fertilization schedule.",
        "preventive": [
            "Monitor regularly for signs of disease.",
            "Maintain proper irrigation and pruning.",
        ],
    },
    "Blueberry___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Acidic fertilizer (ammonium sulfate); maintain soil pH 4.5–5.5.",
        "preventive": ["Mulch with pine bark to maintain soil acidity.", "Monitor for mummy berry disease."],
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "severity": "Medium",
        "treatment": [
            "Apply sulfur-based fungicide or potassium bicarbonate spray.",
            "Remove heavily infected shoots.",
            "Increase air circulation through pruning.",
        ],
        "fertilizer": "Reduce nitrogen; use potassium-rich fertilizer to harden growth.",
        "preventive": [
            "Plant mildew-resistant varieties.",
            "Avoid overhead irrigation.",
            "Apply preventive neem oil spray weekly.",
        ],
    },
    "Cherry_(including_sour)___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced fertilizer; apply in early spring.",
        "preventive": ["Regular pruning for air circulation.", "Monitor for cherry leaf spot."],
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "severity": "High",
        "treatment": [
            "Apply strobilurin or triazole fungicide at early tasseling.",
            "Rotate crops — avoid planting maize in the same field consecutively.",
        ],
        "fertilizer": "Ensure adequate nitrogen and silicon supplementation.",
        "preventive": [
            "Use resistant hybrid corn varieties.",
            "Till crop residue after harvest to reduce inoculum.",
            "Avoid dense planting.",
        ],
    },
    "Corn_(maize)___Common_rust_": {
        "severity": "Medium",
        "treatment": [
            "Apply triazole fungicide (propiconazole) at early rust appearance.",
            "If severe, repeat application after 14 days.",
        ],
        "fertilizer": "Balanced NPK; additional potassium improves rust resistance.",
        "preventive": [
            "Plant rust-resistant maize hybrids.",
            "Scout fields weekly during silking stage.",
            "Avoid late planting in high-infection regions.",
        ],
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "severity": "High",
        "treatment": [
            "Apply fungicide (azoxystrobin, propiconazole) at VT/R1 stage.",
            "Remove severely infected plants in small plots.",
        ],
        "fertilizer": "Adequate nitrogen prevents stress-related susceptibility.",
        "preventive": [
            "Plant resistant hybrids (HtN gene).",
            "Rotate maize with soybean or other non-host crops.",
            "Manage residue through tillage.",
        ],
    },
    "Corn_(maize)___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Standard NPK with split nitrogen application.",
        "preventive": ["Scout for pests and diseases weekly.", "Maintain proper plant spacing."],
    },
    "Grape___Black_rot": {
        "severity": "High",
        "treatment": [
            "Apply mancozeb or myclobutanil fungicide immediately.",
            "Remove and destroy all mummified berries and infected canes.",
            "Spray on a 7–10 day schedule during wet periods.",
        ],
        "fertilizer": "Balanced vine fertilizer; avoid excess nitrogen.",
        "preventive": [
            "Train vines to improve canopy airflow.",
            "Apply dormant-season copper spray.",
            "Clean vineyard debris thoroughly after harvest.",
        ],
    },
    "Grape___Esca_(Black_Measles)": {
        "severity": "High",
        "treatment": [
            "No curative chemical treatment; prune infected wood 30 cm below symptoms.",
            "Paint pruning wounds with wound protectant paste.",
            "Severely infected vines should be removed and replaced.",
        ],
        "fertilizer": "Foliar micronutrient spray (zinc, boron) to reduce stress.",
        "preventive": [
            "Prune only during dry weather.",
            "Disinfect pruning shears between vines.",
            "Avoid mechanical damage to trunks.",
        ],
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "severity": "Medium",
        "treatment": [
            "Apply copper-based fungicide or mancozeb.",
            "Remove heavily infected leaves.",
        ],
        "fertilizer": "Moderate NPK; ensure adequate calcium.",
        "preventive": [
            "Maintain good air circulation in vineyards.",
            "Avoid leaf wetness through drip irrigation.",
            "Apply preventive fungicide before rainy season.",
        ],
    },
    "Grape___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced vine nutrition; potassium-rich in fruiting stage.",
        "preventive": ["Prune annually for plant health.", "Monitor for downy mildew signs."],
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "severity": "High",
        "treatment": [
            "No cure exists — remove and destroy infected trees to prevent spread.",
            "Control Asian citrus psyllid vector with imidacloprid or spinosad.",
            "Nutritional sprays (zinc, manganese, boron) can slow symptom progression.",
        ],
        "fertilizer": "Foliar micronutrient spray to mask symptoms and maintain yield.",
        "preventive": [
            "Use certified disease-free nursery stock.",
            "Inspect trees monthly for psyllid presence.",
            "Install windbreaks to reduce psyllid migration.",
        ],
    },
    "Peach___Bacterial_spot": {
        "severity": "Medium",
        "treatment": [
            "Apply copper bactericide sprays from petal fall through summer.",
            "Prune infected twigs during dry weather.",
        ],
        "fertilizer": "Moderate nitrogen; excess promotes susceptible tender growth.",
        "preventive": [
            "Plant resistant peach varieties.",
            "Avoid overhead irrigation.",
            "Apply preventive copper spray in early spring.",
        ],
    },
    "Peach___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced peach fertilizer applied in early spring.",
        "preventive": ["Annual dormant oil spray.", "Monitor for peach leaf curl in spring."],
    },
    "Pepper,_bell___Bacterial_spot": {
        "severity": "Medium",
        "treatment": [
            "Apply copper-based bactericide (copper hydroxide) every 5–7 days.",
            "Remove infected plants from field.",
            "Avoid working in fields when wet.",
        ],
        "fertilizer": "Calcium nitrate spray helps strengthen cell walls against infection.",
        "preventive": [
            "Use disease-free certified seeds.",
            "Rotate with non-solanaceous crops for 2+ years.",
            "Avoid overhead irrigation.",
        ],
    },
    "Pepper,_bell___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced NPK with calcium supplementation.",
        "preventive": ["Monitor for aphids and thrips.", "Maintain proper plant spacing."],
    },
    "Potato___Early_blight": {
        "severity": "Medium",
        "treatment": [
            "Apply chlorothalonil or mancozeb fungicide every 7–10 days.",
            "Remove lower infected leaves.",
            "Ensure consistent watering to avoid plant stress.",
        ],
        "fertilizer": "Adequate nitrogen prevents premature senescence; add potassium.",
        "preventive": [
            "Plant certified disease-free seed potatoes.",
            "Rotate with non-solanaceous crops.",
            "Hill soil around plants to prevent tuber infection.",
        ],
    },
    "Potato___Late_blight": {
        "severity": "High",
        "treatment": [
            "Apply metalaxyl, cymoxanil, or mancozeb fungicide immediately.",
            "Destroy infected plant material — do NOT compost.",
            "In severe cases: destroy entire crop to protect neighboring fields.",
        ],
        "fertilizer": "Avoid excess nitrogen; add potassium for plant strength.",
        "preventive": [
            "Plant late blight-resistant varieties (e.g., Sarpo Mira).",
            "Apply preventive fungicide during cool, wet weather.",
            "Destroy volunteer potato plants.",
        ],
    },
    "Potato___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced NPK with adequate potassium for tuber development.",
        "preventive": ["Monitor regularly for early blight signs.", "Proper hilling every 2–3 weeks."],
    },
    "Raspberry___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced fertilizer with extra magnesium.",
        "preventive": ["Annual pruning of old canes.", "Mulch to retain moisture and suppress weeds."],
    },
    "Soybean___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Inoculant with Bradyrhizobium japonicum for nitrogen fixation.",
        "preventive": ["Rotate with corn or sorghum.", "Scout regularly for soybean aphid."],
    },
    "Squash___Powdery_mildew": {
        "severity": "Medium",
        "treatment": [
            "Apply potassium bicarbonate, neem oil, or sulfur fungicide.",
            "Remove and dispose of heavily infected leaves.",
        ],
        "fertilizer": "Reduce nitrogen to slow tender shoot production.",
        "preventive": [
            "Plant mildew-resistant squash varieties.",
            "Space plants widely for air circulation.",
            "Avoid overhead irrigation in the evening.",
        ],
    },
    "Strawberry___Leaf_scorch": {
        "severity": "Medium",
        "treatment": [
            "Apply captan or thiram fungicide.",
            "Remove and destroy infected leaves.",
            "Improve field drainage.",
        ],
        "fertilizer": "Balanced fertilizer; avoid excess nitrogen promoting leaf growth.",
        "preventive": [
            "Plant certified disease-free runners.",
            "Use raised beds for better drainage.",
            "Renovate fields after fruiting season.",
        ],
    },
    "Strawberry___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced NPK; add calcium to prevent tip burn.",
        "preventive": ["Mulch with straw to prevent soil splash.", "Monitor for gray mold (Botrytis)."],
    },
    "Tomato___Bacterial_spot": {
        "severity": "Medium",
        "treatment": [
            "Apply copper-based bactericide + mancozeb mixture every 5–7 days.",
            "Remove infected plant material from field.",
            "Avoid working in wet fields.",
        ],
        "fertilizer": "Calcium nitrate spray to strengthen cell walls.",
        "preventive": [
            "Use disease-free certified seeds.",
            "Rotate tomatoes with non-solanaceous crops for 2 years.",
            "Drip irrigation instead of overhead.",
        ],
    },
    "Tomato___Early_blight": {
        "severity": "Medium",
        "treatment": [
            "Apply chlorothalonil, mancozeb, or copper fungicide weekly.",
            "Remove lower infected leaves as soon as spotted.",
            "Stake plants to improve airflow.",
        ],
        "fertilizer": "Consistent nitrogen; add potassium for disease resistance.",
        "preventive": [
            "Mulch under plants to reduce soil splash.",
            "Rotate with non-solanaceous crops.",
            "Plant resistant tomato varieties.",
        ],
    },
    "Tomato___Late_blight": {
        "severity": "High",
        "treatment": [
            "Apply metalaxyl or cymoxanil-based fungicide immediately.",
            "Remove and destroy ALL infected plant material.",
            "Stop overhead irrigation immediately.",
        ],
        "fertilizer": "Reduce nitrogen; foliar potassium to boost resistance.",
        "preventive": [
            "Plant late blight-resistant varieties (e.g., Mountain Magic).",
            "Scout fields after cool, rainy periods.",
            "Apply preventive copper spray every 7–10 days during risk periods.",
        ],
    },
    "Tomato___Leaf_Mold": {
        "severity": "Medium",
        "treatment": [
            "Apply copper-based or chlorothalonil fungicide.",
            "Increase ventilation in greenhouses.",
            "Remove infected leaves promptly.",
        ],
        "fertilizer": "Moderate fertilization; avoid excess humidity via soil mulching.",
        "preventive": [
            "Maintain relative humidity below 85%.",
            "Avoid wetting foliage during irrigation.",
            "Plant resistant varieties.",
        ],
    },
    "Tomato___Septoria_leaf_spot": {
        "severity": "Medium",
        "treatment": [
            "Apply chlorothalonil, mancozeb, or copper fungicide.",
            "Remove infected lower leaves immediately.",
            "Dispose of plant debris after harvest.",
        ],
        "fertilizer": "Balanced fertilizer; ensure adequate calcium.",
        "preventive": [
            "Rotate tomatoes with non-host crops.",
            "Stake and prune for airflow.",
            "Mulch soil to reduce splash dispersal.",
        ],
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "severity": "Medium",
        "treatment": [
            "Apply miticide (abamectin or bifenazate) or insecticidal soap.",
            "Spray the undersides of leaves thoroughly.",
            "Release predatory mites (Phytoseiulus persimilis) as biological control.",
        ],
        "fertilizer": "Avoid excess nitrogen which produces lush growth attractive to mites.",
        "preventive": [
            "Maintain adequate irrigation — mites thrive in hot, dry conditions.",
            "Inspect plants regularly for stippling or webbing.",
            "Avoid broad-spectrum insecticides that kill natural predators.",
        ],
    },
    "Tomato___Target_Spot": {
        "severity": "Medium",
        "treatment": [
            "Apply azoxystrobin or chlorothalonil fungicide.",
            "Remove heavily infected leaves.",
        ],
        "fertilizer": "Balanced NPK; potassium improves plant immunity.",
        "preventive": [
            "Rotate with non-solanaceous crops for 2 years.",
            "Improve field drainage.",
            "Avoid dense planting.",
        ],
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "severity": "High",
        "treatment": [
            "No cure exists — remove and destroy infected plants immediately.",
            "Control whitefly vector with imidacloprid or neem oil.",
            "Use yellow sticky traps to monitor pest levels.",
        ],
        "fertilizer": "Foliar micronutrients to reduce plant stress.",
        "preventive": [
            "Plant TYLCV-resistant tomato varieties.",
            "Use reflective silver mulch to repel whiteflies.",
            "Install insect-proof nets in nurseries.",
        ],
    },
    "Tomato___Tomato_mosaic_virus": {
        "severity": "High",
        "treatment": [
            "No cure — remove and destroy infected plants.",
            "Disinfect tools and hands frequently (10% bleach solution).",
            "Control aphid vectors with neem oil or reflective mulch.",
        ],
        "fertilizer": "Foliar sprays to minimize stress in surviving plants.",
        "preventive": [
            "Use virus-resistant tomato varieties.",
            "Do not handle plants after touching tobacco products.",
            "Wash hands with soap before entering fields.",
        ],
    },
    "Tomato___healthy": {
        "severity": "None",
        "treatment": ["No treatment needed. Plant appears healthy!"],
        "fertilizer": "Balanced NPK; extra calcium and magnesium during fruiting.",
        "preventive": ["Proper staking and pruning.", "Regular pest and disease monitoring."],
    },
}

# Friendly display names (replacing underscores, etc.)
DISPLAY_NAMES = {k: k.replace("___", " – ").replace("_", " ") for k in ADVISORY_DB}


def get_advisory(label: str) -> dict:
    """
    Returns advisory info for a given PlantVillage label.
    Falls back to a generic entry if label not found.
    """
    data = ADVISORY_DB.get(label)
    if data:
        return {
            "disease": DISPLAY_NAMES.get(label, label),
            "severity": data["severity"],
            "treatment": data["treatment"],
            "fertilizer": data["fertilizer"],
            "preventive": data["preventive"],
        }
    # Fallback
    return {
        "disease": label.replace("___", " – ").replace("_", " "),
        "severity": "Unknown",
        "treatment": ["Consult a local agricultural extension officer for diagnosis."],
        "fertilizer": "Apply balanced fertilizer as a general measure.",
        "preventive": ["Monitor plant regularly.", "Ensure proper water and nutrient management."],
    }
