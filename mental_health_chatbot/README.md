# 🌿 MindEase — Mental Health Chatbot

A beautifully designed, beginner-friendly mental health chatbot built with **Python (Flask)** and a polished dark-themed UI. This project demonstrates full-stack web development with a rule-based NLP chatbot, SQLite chat history, and a responsive frontend.

---

## 📸 Features

- 💬 **Real-time chat** with a supportive mental wellness bot
- 🧠 **Rule-based NLP** — keyword matching with randomized empathetic responses
- 💾 **SQLite database** — chat history is saved automatically
- 🎨 **Polished dark UI** — animated blobs, typing indicator, message bubbles
- ⚡ **Quick-reply chips** for fast mood selection
- 🆘 **Crisis resources** — direct helpline links in the sidebar
- 💡 **Daily wellness tips** — randomized every session
- 🗑 **Clear chat** — wipe history and start fresh
- 📱 **Responsive design** — works on mobile too

---

## 📁 Project Structure

```
mental_health_chatbot/
│
├── app.py                  # Flask backend (routes + SQLite)
├── chatbot.py              # Chatbot logic (keyword responses)
├── requirements.txt        # Python dependencies
├── README.md               # This file
│
├── templates/
│   └── index.html          # Frontend (HTML + JS)
│
└── static/
    └── style.css           # Styling (dark theme + animations)
```

---

## ⚙️ Setup & Installation

### Step 1 — Make sure Python is installed

```bash
python --version
# Should be 3.7 or higher
```

### Step 2 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3 — Run the app

```bash
python app.py
```

### Step 4 — Open in browser

```
http://127.0.0.1:5000
```

That's it! 🎉

---

## 🧠 How It Works

```
User types message
       ↓
Frontend sends POST /chat (JSON)
       ↓
Flask receives message in app.py
       ↓
chatbot.py matches keywords → picks random empathetic response
       ↓
Message + reply saved to SQLite (chat_history.db)
       ↓
Bot reply returned as JSON → displayed in UI
```

---

## 🔌 API Endpoints

| Method | Route      | Description                        |
|--------|------------|------------------------------------|
| GET    | `/`        | Serve the chatbot UI               |
| POST   | `/chat`    | Send a message, get a bot reply    |
| GET    | `/history` | Fetch last 50 messages from DB     |
| POST   | `/clear`   | Delete all chat history            |

**Example `/chat` request:**
```json
POST /chat
{ "message": "I feel anxious today" }
```

**Example response:**
```json
{ "reply": "Try the 4-7-8 breathing: inhale 4s, hold 7s, exhale 8s. It really helps calm the mind." }
```

---

## 💡 Upgrade Path (For Resume / Learning)

### 🔹 Level 1 — Easy
- Add more keywords and responses in `chatbot.py`
- Add emoji reactions to messages
- Add a light/dark theme toggle

### 🔹 Level 2 — Intermediate
- Add **NLTK** for tokenization and stemming
- Integrate **TextBlob** for basic sentiment analysis
- Export chat history as PDF

```bash
pip install nltk textblob
```

### 🔹 Level 3 — Advanced 🔥
- Replace rule-based logic with **OpenAI GPT API**
- Add **Speech-to-Text** using the Web Speech API
- Add **user authentication** (Flask-Login)
- Deploy to **Render / Railway / Heroku**

---

## 🛡 Disclaimer

> This chatbot is **not a substitute for professional mental health care**.
> If you or someone you know is in crisis, please reach out to a professional.

**India Resources:**
- iCall: `9152987821`
- Vandrevala Foundation: `1860-2662-345`
- NIMHANS: `080-46110007`

---

## 👨‍💻 Tech Stack

| Layer    | Technology           |
|----------|----------------------|
| Backend  | Python 3, Flask      |
| Database | SQLite (built-in)    |
| Frontend | HTML5, CSS3, Vanilla JS |
| Fonts    | Google Fonts (DM Serif Display, DM Sans) |

---

## 📝 Resume Summary Line

> *"Built MindEase, a full-stack Mental Health Chatbot using Python (Flask), rule-based NLP, and SQLite with a polished dark UI featuring real-time messaging, typing animations, and crisis resource links."*

---

Made with 💙 for mental wellness awareness.
