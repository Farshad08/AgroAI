/**
 * AgroAI – Frontend Application
 * Features: Image upload (drag & drop), API prediction, results display,
 *           advisory rendering, multilingual (English / Malayalam)
 */

// ──────────────────────────────────────────────────
// Configuration
// ──────────────────────────────────────────────────
const API_BASE = "http://localhost:8080";

// ──────────────────────────────────────────────────
// Translations: English + Malayalam
// ──────────────────────────────────────────────────
const TRANSLATIONS = {
  en: {
    heroBadge: "🤖 AI-Powered Detection",
    heroTitle: "Detect Crop Diseases<br/><span class='gradient-text'>Instantly</span>",
    heroSubtitle:
      "Upload a leaf photo and let our deep learning model identify diseases, assess severity, and recommend treatment—in seconds.",
    statDiseases: "Disease Classes",
    statCrops: "Crop Types",
    statAccuracy: "Model Accuracy*",
    uploadTitle: "📸 Upload Leaf Image",
    dropText: "Drag & drop or click to upload",
    dropHint: "JPG or PNG · Max 10 MB",
    cropLabel: "🌾 Crop Type",
    cropAny: "Any / Unknown",
    locationLabel: "📍 Location (optional)",
    locationPlaceholder: "e.g. Kerala, India",
    analyzeBtn: "Analyze Image",
    analyzing: "Analyzing your crop…",
    resultsTitle: "🔎 Detection Results",
    diseaseLabel: "Disease Detected",
    confidenceLabel: "Confidence",
    advisoryTitle: "💡 Smart Farming Advisory",
    treatmentTitle: "Treatment Steps",
    fertilizerTitle: "Fertilizer / Pesticide",
    preventiveTitle: "Preventive Measures",
    resetBtn: "Analyze Another Image",
    footerText: "AgroAI · Powered by MobileNetV2 + PlantVillage dataset · ",
    footerDisclaimer:
      "*Accuracy on PlantVillage test set. Results may vary in field conditions.",
    severityNone: "✅ Healthy",
    severityLow: "🟡 Low Risk",
    severityMedium: "🟠 Medium Risk",
    severityHigh: "🔴 High Risk",
    severityUnknown: "⚪ Unknown",
    errorNoFile: "Please upload an image first.",
    errorApi: "Could not reach the AgroAI server. Is it running on port 8000?",
  },
  ml: {
    heroBadge: "🤖 AI-ശക്തിഗ്രഹണ നിർണ്ണയം",
    heroTitle:
      "വിള രോഗങ്ങൾ<br/><span class='gradient-text'>തൽക്ഷണം</span> കണ്ടുപിടിക്കുക",
    heroSubtitle:
      "ഇലയുടെ ഒരു ഫോട്ടോ അപ്‌ലോഡ് ചെയ്യൂ – AI മോഡൽ സെക്കൻഡുകൾക്കുള്ളിൽ രോഗം, തീവ്രത, ചികിത്സ എന്നിവ നൽകും.",
    statDiseases: "രോഗ വർഗ്ഗങ്ങൾ",
    statCrops: "വിള ഇനങ്ങൾ",
    statAccuracy: "മോഡൽ കൃത്യത*",
    uploadTitle: "📸 ഇലചിത്രം അപ്‌ലോഡ് ചെയ്യുക",
    dropText: "ഡ്രാഗ് & ഡ്രോപ്പ് ചെയ്യുക അല്ലെങ്കിൽ ക്ലിക്ക് ചെയ്യുക",
    dropHint: "JPG അല്ലെങ്കിൽ PNG · പരമാവധി 10 MB",
    cropLabel: "🌾 വിള ഇനം",
    cropAny: "ഏതെങ്കിലും / അജ്ഞാതം",
    locationLabel: "📍 സ്ഥലം (ഓപ്ഷണൽ)",
    locationPlaceholder: "ഉദാ. കേരളം, ഇന്ത്യ",
    analyzeBtn: "ചിത്രം വിശകലനം ചെയ്യുക",
    analyzing: "നിങ്ങളുടെ വിള വിശകലനം ചെയ്യുന്നു…",
    resultsTitle: "🔎 നിർണ്ണയ ഫലങ്ങൾ",
    diseaseLabel: "കണ്ടുപിടിക്കപ്പെട്ട രോഗം",
    confidenceLabel: "ആത്മവിശ്വാസം",
    advisoryTitle: "💡 സ്മാർട്ട് കൃഷി ഉപദേശം",
    treatmentTitle: "ചികിത്സ നടപടികൾ",
    fertilizerTitle: "വളം / കീടനാശിനി",
    preventiveTitle: "പ്രതിരോധ നടപടികൾ",
    resetBtn: "മറ്റൊരു ചിത്രം വിശകലനം ചെയ്യുക",
    footerText: "AgroAI · MobileNetV2 + PlantVillage ഡേറ്റസെറ്റ് · ",
    footerDisclaimer:
      "*PlantVillage ടെസ്റ്റ് സെറ്റിലെ കൃത്യത. ഫീൽഡ് അവസ്ഥകളിൽ വ്യത്യാസം ഉണ്ടാകാം.",
    severityNone: "✅ ആരോഗ്യകരം",
    severityLow: "🟡 കുറഞ്ഞ അപകടം",
    severityMedium: "🟠 മിതമായ അപകടം",
    severityHigh: "🔴 ഉയർന്ന അപകടം",
    severityUnknown: "⚪ അജ്ഞാതം",
    errorNoFile: "ദയവായി ആദ്യം ഒരു ചിത്രം അപ്‌ലോഡ് ചെയ്യൂ.",
    errorApi:
      "AgroAI സെർവ്വർ കണ്ടെത്താൻ കഴിഞ്ഞില്ല. Port 8000-ൽ പ്രവർത്തിക്കുന്നുണ്ടോ?",
  },
};

// ──────────────────────────────────────────────────
// State
// ──────────────────────────────────────────────────
let currentLang = "en";
let selectedFile = null;

// ──────────────────────────────────────────────────
// DOM refs
// ──────────────────────────────────────────────────
const dropZone       = document.getElementById("dropZone");
const fileInput      = document.getElementById("fileInput");
const dropContent    = document.getElementById("dropContent");
const previewImg     = document.getElementById("previewImg");
const analyzeBtn     = document.getElementById("analyzeBtn");
const analyzeBtnText = document.getElementById("analyzeBtnText");
const cropSelect     = document.getElementById("cropSelect");
const locationInput  = document.getElementById("locationInput");

const spinnerOverlay = document.getElementById("spinnerOverlay");
const resultsSection = document.getElementById("resultsSection");
const advisorySection= document.getElementById("advisorySection");

const resultImage    = document.getElementById("resultImage");
const severityBadge  = document.getElementById("severityBadge");
const diseaseName    = document.getElementById("diseaseName");
const confidenceBar  = document.getElementById("confidenceBar");
const confidenceValue= document.getElementById("confidenceValue");
const cropChip       = document.getElementById("cropChip");
const locationChip   = document.getElementById("locationChip");

const treatmentList  = document.getElementById("treatmentList");
const fertilizerText = document.getElementById("fertilizerText");
const preventiveList = document.getElementById("preventiveList");

const resetBtn       = document.getElementById("resetBtn");
const langToggle     = document.getElementById("langToggle");
const langLabel      = document.getElementById("langLabel");

// ──────────────────────────────────────────────────
// Language System
// ──────────────────────────────────────────────────
function applyTranslations(lang) {
  const t = TRANSLATIONS[lang];
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.dataset.i18n;
    if (t[key] !== undefined) {
      el.innerHTML = t[key];
    }
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    const key = el.dataset.i18nPlaceholder;
    if (t[key] !== undefined) el.placeholder = t[key];
  });
  // Update html lang attribute
  document.documentElement.lang = lang === "ml" ? "ml" : "en";
}

langToggle.addEventListener("click", () => {
  currentLang = currentLang === "en" ? "ml" : "en";
  langLabel.textContent = currentLang.toUpperCase();
  applyTranslations(currentLang);
});

// ──────────────────────────────────────────────────
// File Upload — Drop Zone
// ──────────────────────────────────────────────────
dropZone.addEventListener("click", () => fileInput.click());

dropZone.addEventListener("keydown", (e) => {
  if (e.key === "Enter" || e.key === " ") fileInput.click();
});

dropZone.addEventListener("dragover", (e) => {
  e.preventDefault();
  dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", () => {
  dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", (e) => {
  e.preventDefault();
  dropZone.classList.remove("dragover");
  const file = e.dataTransfer.files[0];
  if (file) handleFile(file);
});

fileInput.addEventListener("change", () => {
  if (fileInput.files[0]) handleFile(fileInput.files[0]);
});

function handleFile(file) {
  if (!file.type.startsWith("image/")) {
    showToast("Please upload an image file (JPG or PNG).", "error");
    return;
  }
  if (file.size > 10 * 1024 * 1024) {
    showToast("File size must be under 10 MB.", "error");
    return;
  }

  selectedFile = file;

  const reader = new FileReader();
  reader.onload = (e) => {
    previewImg.src = e.target.result;
    previewImg.classList.remove("hidden");
    dropContent.classList.add("hidden");
  };
  reader.readAsDataURL(file);

  analyzeBtn.disabled = false;
  analyzeBtn.style.opacity = "1";
}

// ──────────────────────────────────────────────────
// Analyze
// ──────────────────────────────────────────────────
analyzeBtn.addEventListener("click", async () => {
  const t = TRANSLATIONS[currentLang];

  if (!selectedFile) {
    showToast(t.errorNoFile, "error");
    return;
  }

  // Hide previous results
  resultsSection.classList.add("hidden");
  advisorySection.classList.add("hidden");

  // Show spinner
  spinnerOverlay.classList.remove("hidden");
  analyzeBtn.disabled = true;

  const formData = new FormData();
  formData.append("file", selectedFile);

  try {
    const response = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      const errData = await response.json().catch(() => ({}));
      throw new Error(errData.detail || `Server error: ${response.status}`);
    }

    const data = await response.json();
    renderResults(data);

  } catch (err) {
    let msg = err.message;
    if (err instanceof TypeError) msg = t.errorApi;
    showToast(msg, "error");
  } finally {
    spinnerOverlay.classList.add("hidden");
    analyzeBtn.disabled = false;
  }
});

// ──────────────────────────────────────────────────
// Render Results
// ──────────────────────────────────────────────────
function renderResults(data) {
  const t = TRANSLATIONS[currentLang];

  // Image
  resultImage.src = previewImg.src;

  // Disease name
  diseaseName.textContent = data.disease || data.label;

  // Confidence bar
  const conf = Math.min(Math.max(parseFloat(data.confidence) || 0, 0), 100);
  confidenceBar.style.width = "0%";
  confidenceValue.textContent = "0%";
  setTimeout(() => {
    confidenceBar.style.width = `${conf}%`;
    animateCount(confidenceValue, conf, 1200);
  }, 50);

  // Severity badge
  const sev = (data.severity || "Unknown").toLowerCase();
  severityBadge.className = "result-image-badge";
  let sevKey = "severityUnknown";
  if (sev === "none")   { severityBadge.classList.add("severity-none"); sevKey = "severityNone"; }
  else if (sev === "low") { severityBadge.classList.add("severity-low"); sevKey = "severityLow"; }
  else if (sev === "medium") { severityBadge.classList.add("severity-medium"); sevKey = "severityMedium"; }
  else if (sev === "high") { severityBadge.classList.add("severity-high"); sevKey = "severityHigh"; }
  else { severityBadge.classList.add("severity-unknown"); }
  severityBadge.textContent = t[sevKey] || data.severity;

  // Metadata chips
  const crop = cropSelect.value;
  const loc  = locationInput.value.trim();
  cropChip.textContent = crop ? `🌾 ${crop}` : "";
  locationChip.textContent = loc ? `📍 ${loc}` : "";

  // Reveal results card
  resultsSection.classList.remove("hidden");
  resultsSection.scrollIntoView({ behavior: "smooth", block: "start" });

  // Advisory
  setTimeout(() => renderAdvisory(data, t), 400);
}

function renderAdvisory(data, t) {
  // Treatment list
  treatmentList.innerHTML = "";
  (data.treatment || []).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    treatmentList.appendChild(li);
  });

  // Fertilizer text
  fertilizerText.textContent = data.fertilizer || "—";

  // Preventive list
  preventiveList.innerHTML = "";
  (data.preventive || []).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    preventiveList.appendChild(li);
  });

  advisorySection.classList.remove("hidden");
  advisorySection.scrollIntoView({ behavior: "smooth", block: "start" });
}

// ──────────────────────────────────────────────────
// Reset
// ──────────────────────────────────────────────────
resetBtn.addEventListener("click", () => {
  selectedFile = null;
  fileInput.value = "";
  previewImg.src = "";
  previewImg.classList.add("hidden");
  dropContent.classList.remove("hidden");
  analyzeBtn.disabled = true;
  resultsSection.classList.add("hidden");
  advisorySection.classList.add("hidden");
  confidenceBar.style.width = "0%";
  confidenceValue.textContent = "0%";
  document.getElementById("uploadSection").scrollIntoView({ behavior: "smooth" });
});

// ──────────────────────────────────────────────────
// Utilities
// ──────────────────────────────────────────────────
function animateCount(el, target, duration) {
  const start = performance.now();
  const from = 0;
  function step(now) {
    const elapsed = now - start;
    const progress = Math.min(elapsed / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3); // ease-out cubic
    const current = from + (target - from) * eased;
    el.textContent = `${current.toFixed(1)}%`;
    if (progress < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

function showToast(message, type = "info") {
  const existing = document.querySelector(".toast");
  if (existing) existing.remove();

  const toast = document.createElement("div");
  toast.className = "toast";
  toast.style.cssText = `
    position: fixed;
    bottom: 2rem;
    left: 50%;
    transform: translateX(-50%) translateY(20px);
    background: ${type === "error" ? "rgba(239,68,68,0.95)" : "rgba(34,197,94,0.95)"};
    color: #fff;
    padding: 14px 24px;
    border-radius: 50px;
    font-size: 0.9rem;
    font-weight: 600;
    font-family: inherit;
    z-index: 9999;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    transition: all 0.4s cubic-bezier(0.4,0,0.2,1);
    max-width: 90vw;
    text-align: center;
    backdrop-filter: blur(10px);
  `;
  toast.textContent = message;
  document.body.appendChild(toast);

  requestAnimationFrame(() => {
    toast.style.transform = "translateX(-50%) translateY(0)";
    toast.style.opacity = "1";
  });

  setTimeout(() => {
    toast.style.opacity = "0";
    toast.style.transform = "translateX(-50%) translateY(20px)";
    setTimeout(() => toast.remove(), 400);
  }, 4000);
}

// ──────────────────────────────────────────────────
// Init
// ──────────────────────────────────────────────────
applyTranslations(currentLang);
