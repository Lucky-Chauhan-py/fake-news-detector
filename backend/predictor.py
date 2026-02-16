import os
import pickle
from backend.preprocessing import clean_text

MODEL_PATH = "models/fake_news_model.pkl"
VECTORIZER_PATH = "models/vectorizer.pkl"

model = None
vectorizer = None

# Try loading trained model
if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
    try:
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        with open(VECTORIZER_PATH, "rb") as f:
            vectorizer = pickle.load(f)
    except Exception:
        model = None
        vectorizer = None

def predict_news(text: str):
    # Fallback logic (no dataset yet)
    if model is None or vectorizer is None:
        keywords = ["click here", "shocking", "miracle", "secret", "guaranteed"]
        lowered = text.lower()

        for k in keywords:
            if k in lowered:
                return "Fake ❌", 65.0

        return "Real ✅", 60.0

    # Actual ML prediction
    cleaned = clean_text(text)
    vector = vectorizer.transform([cleaned])
    pred = model.predict(vector)[0]
    confidence = model.predict_proba(vector).max() * 100

    label = "Real ✅" if pred == 1 else "Fake ❌"
    return label, confidence
