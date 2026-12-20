
from pathlib import Path
from unittest import result
from backend.keyword_extractor import extract_keywords
import joblib
from backend.language_detector import detect_language_ratio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.sarcasm_detector import detect_sarcasm
from backend.readability_analyzer import analyze_readability
from backend.tanglish_normalizer import normalize_tanglish
from backend.aspect_analyzer import analyze_aspects
from pydantic import BaseModel, Field
from backend.sentence_language_detector import detect_sentence_languages
from backend.keyword_extractor import extract_keywords
from backend.emotion_detector import detect_emotion


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "tfidf_char_baseline.joblib"

model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="TANGLEX API",
    description="Tamil-English Code-Mixed Sentiment Analysis",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
allow_origins=[
    "http://localhost:5173",
    "http://localhost:5174",
    "https://tanglex.netlify.app"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class PredictionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

@app.post("/muril-predict")
def muril_predict(request: PredictionRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    try:
        from backend.muril_sentiment import predict_muril_sentiment
        result = predict_muril_sentiment(text)
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="MuRIL model is currently unavailable."
        )

    return {
        "input_text": text,
        "predicted_sentiment": result["sentiment"],
        "confidence": result["confidence"],
        "probabilities": result["probabilities"]
    }
@app.get("/")
def home():
    return {
        "message": "Welcome to TANGLEX API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": "Character TF-IDF"
    }


@app.post("/predict")
def predict(request: PredictionRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid sentence."
        )

    prediction = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]

    confidence = {
        label: round(float(probability) * 100, 2)
        for label, probability in zip(model.classes_, probabilities)
    }

    return {
        "input_text": text,
        "predicted_sentiment": str(prediction),
        "confidence": confidence
    }

class KeywordRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/keywords")
def keywords(request: KeywordRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    extracted_keywords = extract_keywords(text)

    return {
        "input_text": text,
        "keywords": extracted_keywords,
        "total_keywords": len(extracted_keywords)
    }

class EmotionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/emotion")
def emotion(request: EmotionRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    result = detect_emotion(text)

    return {
        "input_text": text,
        "predicted_emotion": result["predicted_emotion"],
        "confidence": result["confidence"],
        "emotion_scores": result["emotion_scores"]
    }

class AspectRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/aspects")
def aspects(request: AspectRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    results = analyze_aspects(text)

    return {
        "input_text": text,
        "aspects": results,
        "total_aspects": len(results)
    }

class NormalizeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/normalize")
def normalize_text(request: NormalizeRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    normalized_text = normalize_tanglish(text)

    return {
        "original_text": text,
        "normalized_text": normalized_text
    }

class LanguageRatioRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/language-ratio")
def language_ratio(request: LanguageRatioRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    result = detect_language_ratio(text)

    return {
        "input_text": text,
        "language_analysis": result
    }

class SarcasmRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/sarcasm")
def sarcasm_analysis(request: SarcasmRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    result = detect_sarcasm(text)

    return {
        "input_text": text,
        "sarcasm_analysis": result
    }

class ReadabilityRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/readability")
def readability_analysis(request: ReadabilityRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    result = analyze_readability(text)

    return {
        "input_text": text,
        "readability_analysis": result
    }

class SentenceLanguageRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


@app.post("/sentence-language")
def sentence_language_analysis(request: SentenceLanguageRequest):
    text = request.text.strip()

    if not text:
        raise HTTPException(
            status_code=400,
            detail="Please enter valid text."
        )

    result = detect_sentence_languages(text)

    return {
        "input_text": text,
        "sentence_language_analysis": result
    }
