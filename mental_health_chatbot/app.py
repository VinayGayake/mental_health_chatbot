from flask import Flask, render_template, request, jsonify
from chatbot import get_response
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

# ── Database setup ──────────────────────────────────────────────────────────
DB_PATH = "chat_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            sender    TEXT    NOT NULL,
            message   TEXT    NOT NULL,
            timestamp TEXT    NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_message(sender, message):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO messages (sender, message, timestamp) VALUES (?, ?, ?)",
        (sender, message, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()

# ── Routes ───────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please type something so I can help 😊"})

    save_message("user", user_message)
    bot_reply = get_response(user_message)
    save_message("bot", bot_reply)

    return jsonify({"reply": bot_reply})

@app.route("/history", methods=["GET"])
def history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT sender, message, timestamp FROM messages ORDER BY id DESC LIMIT 50")
    rows = cursor.fetchall()
    conn.close()
    messages = [{"sender": r[0], "message": r[1], "timestamp": r[2]} for r in rows]
    return jsonify({"history": messages[::-1]})

@app.route("/clear", methods=["POST"])
def clear():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM messages")
    conn.commit()
    conn.close()
    return jsonify({"status": "cleared"})

# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    init_db()
    print("\n✅  Mental Health Chatbot is running!")
    print("👉  Open your browser at: http://127.0.0.1:5000\n")
    app.run(debug=True)
