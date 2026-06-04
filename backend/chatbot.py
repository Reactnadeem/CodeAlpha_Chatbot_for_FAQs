import json
import numpy as np
import spacy

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from transformers import pipeline

# ---------------- LOAD MODELS ----------------

nlp = spacy.load("en_core_web_sm")

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# AI fallback model
free_ai = pipeline("text-generation", model="distilgpt2")

# ---------------- FAQ LOADING ----------------

with open("faq_data.json", "r", encoding="utf-8") as f:
    faqs = json.load(f)

questions = [faq["question"] for faq in faqs]

# ---------------- PREPROCESS ----------------


def preprocess(text):

    text = text.lower()

    abbreviations = {
        "ai": "artificial intelligence",
        "ml": "machine learning",
        "nlp": "natural language processing",
        "dl": "deep learning",
    }

    for short, full in abbreviations.items():
        text = text.replace(short, full)

    doc = nlp(text)

    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct]

    return " ".join(tokens)


# ---------------- FAQ EMBEDDINGS ----------------

processed_questions = [preprocess(q) for q in questions]

faq_embeddings = embedding_model.encode(processed_questions)

# ---------------- AI FALLBACK ----------------


def get_free_ai_response(user_input):

    prompt = f"User: {user_input}\n" f"Assistant:"

    result = free_ai(
        prompt, max_length=100, temperature=0.7, do_sample=True, truncation=True
    )

    generated = result[0]["generated_text"]

    if "Assistant:" in generated:
        generated = generated.split("Assistant:")[-1].strip()

    if len(generated) < 5:
        generated = "Sorry, I could not find a suitable answer."

    return generated


# ---------------- MAIN CHAT FUNCTION ----------------


def get_response(user_input):

    if not user_input or not user_input.strip():

        return {
            "answer": "Please enter a valid question.",
            "confidence": 0,
            "source": "validation",
        }

    cleaned_input = preprocess(user_input)

    query_embedding = embedding_model.encode([cleaned_input])

    scores = cosine_similarity(query_embedding, faq_embeddings)[0]

    best_index = int(np.argmax(scores))

    confidence = float(scores[best_index])

    print(f"Question: {user_input}")
    print(f"Best Match: {questions[best_index]}")
    print(f"Confidence: {confidence:.4f}")

    # FAQ Answer
    if confidence >= 0.65:

        return {
            "answer": faqs[best_index]["answer"],
            "confidence": round(confidence, 4),
            "source": "faq",
        }

    # AI Fallback
    ai_answer = get_free_ai_response(user_input)

    return {
        "answer": ai_answer,
        "confidence": round(confidence, 4),
        "source": "free_ai",
    }
