from transformers import pipeline
import requests

# Emotion detection model
emotion_classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    return_all_scores=True
)

# Intent detection model
intent_classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)

# Chat memory
chat_context = {}

# ------------------------------------
# Emotion Detection
# ------------------------------------
def detect_emotion(text):
    emotions = emotion_classifier(text)[0]
    return max(emotions, key=lambda x: x['score'])['label']

# ------------------------------------
# Intent Detection
# ------------------------------------
def detect_intent(text):
    labels = ["emotional_support", "general_query", "transaction", "technical_help"]
    result = intent_classifier(text, labels)
    return result['labels'][0]

# ------------------------------------
# Context Handling
# ------------------------------------
def update_context(user, message):
    if user not in chat_context:
        chat_context[user] = []
    chat_context[user].append(message)
    return chat_context[user][-3:]

# ------------------------------------
# Ollama LLaMA 3.2 Response Generator
# ------------------------------------
def generate_response(prompt):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    }
    response = requests.post(url, json=payload, timeout=300)
    return response.json()["response"]

# ------------------------------------
# Main Chatbot Pipeline
# ------------------------------------
def chatbot_pipeline(user, message):
    emotion = detect_emotion(message)
    intent = detect_intent(message)
    context = update_context(user, message)

    prompt = f"""
You are an emotionally intelligent AI chatbot.

Emotion: {emotion}
Intent: {intent}
Context: {context}

User: {message}

Provide a helpful, polite, emotionally aware, and accurate response.
AI:
"""

    reply = generate_response(prompt)
    return reply.strip(), emotion, intent
