import nltk
import re
import random
from datetime import datetime

nltk.download('punkt', quiet=True)

pairs = [
    # ─── Greetings ───
    (r'\b(hi|hello|hey|good morning|good evening|good afternoon|howdy|greetings|sup|what\'s up)\b',
     ["Hello! 👋 How can I help you today?",
      "Hey there! What's on your mind?",
      "Hi! Great to see you. What can I do for you?",
      "Hello! Ready to assist — what do you need?"]),

    # ─── Identity ───
    (r'what is your name|who are you|what should i call you',
     ["I'm ChatBot AI, your friendly digital assistant! 🤖",
      "You can call me ChatBot! I'm here to help."]),

    (r'who (made|created|built|developed) you|who is your (creator|developer|maker)',
     ["I was created by a developer using Python and Flask! 🐍"]),

    # ─── Status ───
    (r'how are you|how\'s it going|you okay|are you well',
     ["I'm doing great, thanks for asking! How about you? 😊",
      "All systems running smoothly! Ready to help. 🚀",
      "Fantastic! Every conversation makes my day better. What's up?"]),

    # ─── Capabilities ───
    (r'what can you do|what are your (features|abilities|skills)|help me understand you',
     ["I can chat, tell jokes, share motivational quotes, answer questions about time & date, and keep you company! Try asking me anything 😊"]),

    # ─── Emotions ───
    (r'i (feel|am|\'m) (sad|unhappy|down|depressed|low|upset)',
     ["I'm sorry to hear that. 💙 Remember, tough moments pass. I'm here if you want to talk.",
      "That sounds hard. Take a deep breath — you're not alone. 💙"]),

    (r'i (feel|am|\'m) (happy|great|awesome|wonderful|good|excited)',
     ["That's amazing! 🎉 Keep that energy going!",
      "Love to hear it! 😊 What's making your day so good?"]),

    (r'i (feel|am|\'m) (angry|mad|frustrated|irritated|annoyed)',
     ["I hear you. Take a breath — it's okay to feel that way. Want to talk about it? 😤➡️😊"]),

    (r'i (feel|am|\'m) (anxious|nervous|worried|stressed|overwhelmed)',
     ["Anxiety can be tough. Try grounding yourself: name 5 things you can see right now. 🌿",
      "It's okay to feel overwhelmed. One step at a time. 💪"]),

    # ─── Jokes ───
    (r'tell me a joke|joke please|make me laugh|say something funny',
     ["Why did the computer go to therapy? Too many bytes of emotional baggage! 😄",
      "Why was the programmer cold? They left Windows open! 🥶",
      "Why don't programmers like nature? Too many bugs! 🐛",
      "I told my computer I needed a break. Now it won't stop sending me vacation ads. 😂",
      "Why do Java developers wear glasses? Because they don't C#! 👓"]),

    # ─── Motivational ───
    (r'motivate me|inspire me|i need motivation|give me a quote',
     ['"The only way to do great work is to love what you do." – Steve Jobs 💡',
      '"In the middle of difficulty lies opportunity." – Einstein ✨',
      '"It does not matter how slowly you go as long as you do not stop." – Confucius 🏃',
      '"Believe you can and you\'re halfway there." – Theodore Roosevelt 💪']),

    # ─── Time / Date ───
    (r'\b(time|clock|what time)\b',
     [f"The current time is {datetime.now().strftime('%I:%M %p')} ⏰ (server time)"]),

    (r'\b(date|today|what day|current date)\b',
     [f"Today is {datetime.now().strftime('%A, %B %d %Y')} 📅"]),

    # ─── Weather ───
    (r'weather|forecast|temperature|is it raining|will it rain',
     ["I can't check live weather, but I recommend checking weather.com or your phone's weather app! ☀️🌧️"]),

    # ─── Thank you ───
    (r'thank(s| you)|thx|ty',
     ["You're welcome! 😊 Let me know if there's anything else I can help with.",
      "Happy to help! 🎉",
      "Anytime! That's what I'm here for. 🤖"]),

    # ─── Farewell ───
    (r'\b(bye|goodbye|see you|later|ciao|take care|farewell)\b',
     ["Goodbye! Have a wonderful day! 👋",
      "See you later! Take care! 🌟",
      "Bye! Come back anytime. 😊"]),

    # ─── Assistance ───
    (r'(help|assist|support)( me)?',
     ["Of course! What do you need help with? 😊",
      "I'm here! What can I assist you with today?"]),

    # ─── Math / Calculations ───
    (r'(\d+)\s*[\+\-\*\/]\s*(\d+)',
     ["I can do basic math — but for accurate calculations, try your device's calculator app! 🧮"]),

    # ─── Fallback ───
    (r'(.*)',
     ["Hmm, I'm not sure about that. Could you rephrase? 🤔",
      "Interesting question! I'm still learning. Try asking differently 😊",
      "I didn't quite catch that. Can you elaborate? 🤖",
      "Good question! I'm not sure yet, but I'm always learning. 📚"]),
]


def chatbot_response(user_input: str) -> str:
    """Match user input against patterns and return a response."""
    text = user_input.lower().strip()
    for pattern, responses in pairs:
        if re.search(pattern, text, re.IGNORECASE):
            return random.choice(responses)
    return "I'm not sure how to respond to that, but I'm always here to help! 😊"
