from flask import Flask, request, jsonify # pyright: ignore[reportMissingImports]
import os
import sqlite3

# Import your AI engine and database save function
from ai_engine import chatbot_pipeline   # your existing AI logic
from database import save_chat           # your existing DB save logic

app = Flask(__name__)

# ====================================
# Ensure database folder exists
# ====================================
db_folder = os.path.join("database")
if not os.path.exists(db_folder):
    os.makedirs(db_folder)

db_path = os.path.join(db_folder, "chatbot.db")

# ====================================
# Database connection (optional, if save_chat uses it)
# ====================================
def get_db_connection():
    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

# ====================================
# Health check
# ====================================
@app.route('/')
def home():
    return "Flask backend is running!"

# ====================================
# Chat endpoint using real AI
# ====================================
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_msg = data.get("message", "")
    user = data.get("user", "guest")

    # --- Call your AI pipeline ---
    try:
        reply, emotion, intent = chatbot_pipeline(user, user_msg)
    except Exception as e:
        reply = "Sorry, something went wrong."
        emotion = "neutral"
        intent = "error"
        print(f"Error in chatbot_pipeline: {e}")

    # --- Save chat to DB ---
    try:
        save_chat(user, user_msg, reply, emotion, intent)
    except Exception as e:
        print(f"Error saving chat: {e}")

    return jsonify({
        "reply": reply,
        "emotion": emotion,
        "intent": intent
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
