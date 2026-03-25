import random

responses = {
    "hello": [
        "Hi there 😊 How are you feeling today?",
        "Hello! I'm here for you. What's on your mind?",
        "Hey! Glad you reached out. How can I support you today?"
    ],
    "hi": [
        "Hi! 😊 What's going on today?",
        "Hello there! How are you feeling right now?"
    ],
    "sad": [
        "I'm really sorry you're feeling this way 💙 You're not alone in this.",
        "It's okay to feel sad sometimes. I'm here to listen — want to share more?",
        "That sounds tough. Remember, it's okay to not be okay. I'm here with you 💙"
    ],
    "unhappy": [
        "I hear you. It's okay to feel this way — want to talk about what's going on?",
        "I'm sorry you're going through this. You don't have to face it alone 💙"
    ],
    "happy": [
        "That's wonderful to hear! 😊 What's been making you feel good?",
        "Yay! Keep that positive energy going! 🌟",
        "So glad to hear that! Happiness looks good on you 😊"
    ],
    "good": [
        "Really glad to hear that! 😊 Keep it up!",
        "That's great! What's been going well for you?"
    ],
    "stress": [
        "Take a slow, deep breath. You're doing better than you think 🌿",
        "Stress can be overwhelming. Try stepping away for a few minutes — even a short walk helps.",
        "It's okay to feel stressed. Be gentle with yourself. Would you like some calming tips?"
    ],
    "stressed": [
        "I understand. Stress is hard. Take things one step at a time 🌱",
        "Let's breathe together. Inhale slowly... exhale. You've got this 💪"
    ],
    "anxious": [
        "Anxiety can feel really heavy 💙 Try grounding yourself — name 5 things you can see around you.",
        "I'm here with you. Take a slow breath. You are safe right now."
    ],
    "anxiety": [
        "Living with anxiety is tough. You're brave for reaching out 💙",
        "Try the 4-7-8 breathing: inhale 4s, hold 7s, exhale 8s. It really helps calm the mind."
    ],
    "lonely": [
        "Loneliness is painful 💙 But reaching out like this takes courage. I'm here.",
        "You are not alone — even if it feels that way. I'm glad you're talking to me."
    ],
    "alone": [
        "You're not alone. I'm here and I'm listening 💙",
        "Even in the hardest moments, you don't have to face things alone. I'm here."
    ],
    "tired": [
        "Rest is important. Be kind to yourself — you can't pour from an empty cup 🌿",
        "It sounds like you need some rest. Your mind and body deserve care."
    ],
    "exhausted": [
        "That sounds really draining. Please take time to rest — you deserve it 🌿",
        "Sometimes exhaustion is a sign we need to slow down. Be gentle with yourself."
    ],
    "angry": [
        "It's okay to feel angry. Your feelings are valid 💙 Want to talk about what happened?",
        "Anger is a natural emotion. Try taking a few deep breaths before responding to anything."
    ],
    "frustrated": [
        "Frustration can be really overwhelming. I'm here to listen 💙",
        "That sounds really frustrating. Want to share more about what's going on?"
    ],
    "depressed": [
        "I'm really sorry you're feeling this way 💙 Please know you matter and help is available.",
        "Depression is serious, and it's brave to talk about it. You are not alone — please consider speaking to a professional too 💙"
    ],
    "depression": [
        "Thank you for sharing that with me 💙 You are not alone. Please also consider reaching out to a mental health professional.",
        "Depression is tough, but it's treatable. You deserve support and care 💙"
    ],
    "help": [
        "I'm here to help 😊 Tell me what's going on — I'm listening.",
        "Of course! What would you like to talk about?"
    ],
    "okay": [
        "Just okay? Would you like to share more about how you're really feeling?",
        "Sometimes 'okay' hides a lot. I'm here if you want to talk 😊"
    ],
    "fine": [
        "That's good! Though if anything is on your mind, feel free to share 😊",
        "Glad to hear! How has your day been treating you?"
    ],
    "thanks": [
        "You're very welcome 😊 I'm always here for you.",
        "Anytime! Take care of yourself 💙"
    ],
    "thank you": [
        "Of course! You deserve support 😊",
        "Happy to be here for you. Take care 💙"
    ],
    "bye": [
        "Take care of yourself 💙 Come back anytime you need to talk.",
        "Goodbye! Remember — you matter and you are enough 🌟"
    ],
    "default": [
        "Can you tell me more about how you're feeling?",
        "I'm here to listen. Please share as much or as little as you'd like.",
        "Thank you for sharing that. How long have you been feeling this way?",
        "I hear you 💙 You don't have to go through this alone."
    ]
}

def get_response(user_input):
    user_input = user_input.lower().strip()

    # Check for multi-word keys first (e.g. "thank you")
    for key in sorted(responses.keys(), key=len, reverse=True):
        if key in user_input:
            return random.choice(responses[key])

    return random.choice(responses["default"])
