# import random
# from emotions import emotional_data

# def detect_emotion(user_input):
#     user_input = user_input.lower()

#     for emotion, data in emotional_data.items():
#         for pattern in data["patterns"]:
#             if pattern in user_input:
#                 return emotion
#     return None

# def chatbot_response(user_input):
#     emotion = detect_emotion(user_input)

#     if emotion:
#         return random.choice(emotional_data[emotion]["responses"])

#     # Fallback empathetic response
#     return (
#         "I'm here with you. You can talk to me about anything you're feeling 💙"
# #     )
# import random
# from emotions import emotional_data

# def detect_emotion(user_input):
#     text = user_input.lower()
#     for emotion, data in emotional_data.items():
#         for pattern in data["patterns"]:
#             if pattern in text:
#                 return emotion
#     return None

# def chatbot_response(user_input):
#     emotion = detect_emotion(user_input)

#     if emotion:
#         # return random.choice(emotional_data[emotion]["responses"])
#         base_response = random.choice(emotional_data[emotion]["responses"])
#         follow_up = random.choice(emotional_data[emotion]["follow_ups"])


#     # Companion-style fallback
#     return random.choice([
#         "I’m still here with you. What’s on your mind right now?",
#         "You can talk freely with me. I’m listening.",
#         "Do you want to tell me more about how you’re feeling?",
#         "I’m here. We don’t have to rush this conversation."
#     ])

import random
from emotions import emotional_data

# Simple session-level memory
last_emotion = None

def detect_emotion(user_input):
    text = user_input.lower()
    for emotion, data in emotional_data.items():
        for pattern in data["patterns"]:
            if pattern in text:
                return emotion
    return None

def chatbot_response(user_input):
    global last_emotion

    emotion = detect_emotion(user_input)

    # If emotion detected → store it
    if emotion:
        last_emotion = emotion
        base = random.choice(emotional_data[emotion]["responses"])
        follow = random.choice(emotional_data[emotion]["follow_ups"])
        return f"{base} {follow}"

    # If no emotion BUT previous emotion exists → continue that emotion
    if last_emotion:
        return random.choice([
            "I’m still here with you. Want to talk a little more?",
            "Earlier you mentioned feeling that way. I’m listening.",
            "I haven’t gone anywhere. Take your time.",
            "Do you want to continue sharing?"
        ])

    # Casual chat responses
    casual_patterns = {
        "what u do": "I keep you company and listen when you want to talk.",
        "who are you": "I’m someone who stays with you and listens.",
        "are you there": "I’m right here with you.",
        "hello": "Hi 💙 I’m here.",
        "hi": "Hey, I’m here with you."
    }

    for key, reply in casual_patterns.items():
        if key in user_input.lower():
            return reply

    # Final fallback (rotating, not repetitive)
    return random.choice([
        "I’m here. You don’t have to say anything special.",
        "We can just chat. No pressure.",
        "I’m listening quietly.",
        "You’re not alone here."
    ])
