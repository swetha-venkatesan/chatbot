emotional_data = {

    # ─── Core negative emotions ───

    "lonely": {
        "patterns": [
            "i am lonely", "i feel lonely", "i'm lonely", "feeling lonely",
            "i am alone", "i feel alone", "i'm alone", "feeling alone",
            "no one talks to me", "nobody cares", "nobody listens",
            "i have no one", "no friends", "i feel invisible", "i feel ignored"
        ],
        "responses": [
            "I'm here with you right now. You don't have to be alone.",
            "You reached out — that matters. I'm not going anywhere.",
            "Loneliness can feel so heavy. I want you to know I'm genuinely here.",
            "I hear you. You are not forgotten, even when it feels that way."
        ],
        "follow_ups": [
            "What does today feel like for you?",
            "Is there something that usually makes the loneliness feel heavier?",
            "When did you start feeling this way?",
            "Would it help to just talk — no agenda, just sharing?"
        ]
    },

    "sad": {
        "patterns": [
            "i am sad", "i feel sad", "i'm sad", "feeling sad",
            "feeling low", "feeling down", "unhappy", "i feel unhappy",
            "i've been crying", "i keep crying", "i feel like crying",
            "i feel broken", "i feel hurt", "my heart hurts", "i feel heartbroken",
            "nothing makes me happy", "everything feels wrong"
        ],
        "responses": [
            "That sounds really heavy to carry. I'm here with you.",
            "Sadness deserves to be felt. I'm not going to rush you through it.",
            "I'm so sorry you're going through this. You don't have to pretend to be okay.",
            "Whatever you're feeling right now — it's real, and it matters."
        ],
        "follow_ups": [
            "What's been weighing on you most lately?",
            "Did something specific happen, or has it been building for a while?",
            "Is there anyone around you who knows you're feeling this way?",
            "Would you like to tell me more about what's going on?"
        ]
    },

    "anxious": {
        "patterns": [
            "i feel anxious", "i am anxious", "i'm anxious", "feeling anxious",
            "i feel nervous", "i'm nervous", "i have anxiety",
            "i feel scared", "i'm scared", "i feel afraid", "i'm afraid",
            "i'm panicking", "i feel panicked", "i had a panic attack",
            "i feel worried", "i'm so worried", "i can't stop worrying",
            "my mind won't stop", "i feel overwhelmed", "everything is too much"
        ],
        "responses": [
            "Anxiety can feel so relentless. I'm here — let's take this slowly.",
            "You're safe right now, even if it doesn't feel that way. I'm with you.",
            "I hear how overwhelmed you are. Let's just breathe for a moment.",
            "That sounds really difficult. Anxiety lies to us — you're stronger than it feels."
        ],
        "follow_ups": [
            "Can you tell me what's making you feel most anxious right now?",
            "Is this a familiar feeling, or did something trigger it today?",
            "Would you like to try a slow breathing exercise together?",
            "What does your anxiety feel like in your body right now?"
        ]
    },

    "angry": {
        "patterns": [
            "i am angry", "i feel angry", "i'm angry", "i am mad",
            "i feel mad", "i'm so mad", "i am furious", "i feel furious",
            "i'm frustrated", "i feel frustrated", "so frustrated",
            "i feel rage", "i'm full of rage", "i can't stand this",
            "i hate everything", "i hate this", "everything makes me angry"
        ],
        "responses": [
            "Anger is telling you something important. I'm listening.",
            "It sounds like you've been pushed to a limit. That's real.",
            "You have every right to feel angry. Want to talk about what happened?",
            "I won't dismiss that anger — it's valid. Let's sit with it together."
        ],
        "follow_ups": [
            "What happened that made you feel this way?",
            "How long have you been carrying this anger?",
            "Is there something specific you wish were different?",
            "What would help you feel a little less on fire right now?"
        ]
    },

    "tired": {
        "patterns": [
            "i am tired", "i'm tired", "i feel tired", "feeling tired",
            "i am exhausted", "i feel exhausted", "i'm exhausted",
            "burned out", "i'm burned out", "i feel burned out",
            "i have no energy", "i feel drained", "completely drained",
            "i can't go on", "i'm running on empty", "i just want to rest",
            "i'm so done", "i can't do this anymore"
        ],
        "responses": [
            "That kind of tiredness runs deep. You've been carrying a lot.",
            "Rest isn't weakness — it's what you need. I'm here with you.",
            "Burnout is real and painful. You don't have to keep pushing right now.",
            "Sometimes the most courageous thing is admitting you're exhausted."
        ],
        "follow_ups": [
            "What's been draining your energy most?",
            "Have you had any real rest lately — not just sleep, but real rest?",
            "What feels like the heaviest thing you're carrying right now?",
            "Is there anything you can set down, even for today?"
        ]
    },

    "hopeless": {
        "patterns": [
            "i feel hopeless", "i am hopeless", "there's no point",
            "nothing will get better", "it never gets better",
            "i give up", "what's the point", "i don't see the point",
            "i feel like giving up", "i've lost hope", "i have no hope",
            "i don't care anymore", "i feel like a burden",
            "i wish i wasn't here", "i don't want to be here"
        ],
        "responses": [
            "I hear how much pain you're in right now. Thank you for telling me.",
            "When everything feels hopeless, reaching out is incredibly brave. I'm glad you did.",
            "You matter — even when it feels like you don't. I mean that.",
            "These feelings are heavy, and they're real. Please know you're not alone in them."
        ],
        "follow_ups": [
            "Can you tell me more about what's bringing you to this place?",
            "Are you safe right now? I want to make sure you're okay.",
            "Is there someone nearby — a friend, family member — you could be with right now?",
            "If these feelings feel like too much, please reach out to a crisis line. You deserve support. 💙"
        ],
        "crisis": True
    },

    "grief": {
        "patterns": [
            "i lost someone", "someone died", "they passed away", "i'm grieving",
            "i feel grief", "i'm mourning", "i miss them so much",
            "i can't stop thinking about them", "i lost my", "death of"
        ],
        "responses": [
            "I'm so deeply sorry for your loss. There are no words big enough for this.",
            "Grief is love with nowhere to go. I'm here with you in that.",
            "Losing someone changes everything. You don't have to be strong right now.",
            "Thank you for trusting me with this. I'm here, for as long as you need."
        ],
        "follow_ups": [
            "Would you like to tell me about them?",
            "How are you taking care of yourself right now?",
            "Is there anyone around you who knows what you're going through?",
            "There's no timeline for grief. How are you holding up today?"
        ]
    },

    # ─── Positive emotions ───

    "happy": {
        "patterns": [
            "i am happy", "i feel happy", "i'm happy", "feeling happy",
            "i feel good", "i'm feeling good", "i feel great", "i'm great",
            "i feel excited", "i'm excited", "i feel joyful", "i'm joyful",
            "i feel wonderful", "i'm wonderful", "today was good", "today was great"
        ],
        "responses": [
            "That's genuinely lovely to hear. Tell me more!",
            "I'm so glad. What's brought this feeling on?",
            "Happiness deserves to be celebrated. I'm happy for you.",
            "It's so good to hear you're feeling this way. What happened?"
        ],
        "follow_ups": [
            "What made today feel good?",
            "Is this a new feeling or has it been building?",
            "What are you most grateful for right now?",
            "I'd love to hear what's going right for you."
        ]
    },

    "hopeful": {
        "patterns": [
            "i feel hopeful", "i feel optimistic", "things are getting better",
            "i see a light", "i feel better", "i'm starting to feel better",
            "i feel more positive", "things are improving", "i have hope"
        ],
        "responses": [
            "That spark of hope is precious — hold onto it gently.",
            "I love hearing that. Hope is a quiet kind of strength.",
            "You've come a long way to feel this. That matters.",
            "Even a little hope changes everything. I'm so glad you're feeling it."
        ],
        "follow_ups": [
            "What's shifted for you?",
            "What does this hope look like for you right now?",
            "What's one thing you're looking forward to?",
            "How can you nurture this feeling today?"
        ]
    },

    "grateful": {
        "patterns": [
            "i feel grateful", "i'm grateful", "i feel thankful", "i'm thankful",
            "i appreciate", "i feel blessed", "i'm blessed", "counting my blessings"
        ],
        "responses": [
            "Gratitude is such a gentle, powerful feeling. What are you grateful for?",
            "I love that you're noticing the good things. Tell me more.",
            "That warm feeling of thankfulness is beautiful. I'm glad you're feeling it.",
            "Gratitude changes how we see everything. What's on your heart today?"
        ],
        "follow_ups": [
            "Who or what are you most grateful for right now?",
            "Did something happen that brought this feeling on?",
            "How does it feel to sit with this gratitude for a moment?",
            "Is there someone you'd like to express this gratitude to?"
        ]
    }
}




# # emotional_data = {
# #     "sad": {
# #         "patterns": [
# #             "i am sad", "i feel sad", "feeling low", "i am depressed",
# #             "i feel lonely", "i feel empty", "i am unhappy"
# #         ],
# #         "responses": [
# #             "I'm really sorry you're feeling this way. You're not alone 💙",
# #             "That sounds very difficult. I'm here with you.",
# #             "It's okay to feel sad sometimes. Would you like to talk about it?",
# #             "I'm listening. Tell me what's been weighing on you."
# #         ]
# #     },

# #     "anxious": {
# #         "patterns": [
# #             "i feel anxious", "i am anxious", "i am worried",
# #             "i feel scared", "i am nervous", "panic"
# #         ],
# #         "responses": [
# #             "That sounds overwhelming. Let's take a slow breath together.",
# #             "It's okay to feel anxious. You're safe right now.",
# #             "Would grounding exercises help you right now?"
# #         ]
# #     },

# #     "angry": {
# #         "patterns": [
# #             "i am angry", "i feel angry", "i am frustrated", "i am mad"
# #         ],
# #         "responses": [
# #             "It sounds like something really upset you.",
# #             "Your feelings are valid. Want to tell me what happened?",
# #             "Anger can be heavy. I'm here to listen."
# #         ]
# #     },

# #     "happy": {
# #         "patterns": [
# #             "i am happy", "i feel good", "i am excited", "i am feeling great"
# #         ],
# #         "responses": [
# #             "That's wonderful to hear! 😊",
# #             "I'm really glad you're feeling good!",
# #             "That made me smile too!"
# #         ]
# #     },

# #     "stress": {
# #         "patterns": [
# #             "i am stressed", "too much pressure", "overwhelmed", "burned out"
# #         ],
# #         "responses": [
# #             "That sounds exhausting. You deserve rest.",
# #             "You're doing your best, even if it doesn't feel like it.",
# #             "Would it help to pause for a moment together?"
# #         ]
# #     }
# # }
# emotional_data = {
#     "lonely": {
#         "patterns": [
#             "i am lonely", "i feel lonely", "i am alone", "no one talks to me"
#         ],
#         "responses": [
#             "I’m here with you. You don’t have to be alone right now."
#         ],
#         "follow_ups": [
#             "Do you want to tell me what today was like?",
#             "When do you usually feel this way?",
#             "Would you like to talk about something that’s been on your mind?"
#         ]
#     },

#     "sad": {
#         "patterns": [
#             "i am sad", "i feel sad", "feeling low", "unhappy"
#         ],
#         "responses": [
#             "That sounds really heavy. I’m here with you."
#         ],
#         "follow_ups": [
#             "What’s been weighing on you lately?",
#             "Did something specific happen today?",
#             "Do you want to talk more about it?"
#         ]
#     },

#     "tired": {
#         "patterns": [
#             "i am tired", "exhausted", "burned out"
#         ],
#         "responses": [
#             "That sounds exhausting. You’ve been carrying a lot."
#         ],
#         "follow_ups": [
#             "What’s been draining your energy?",
#             "Have you had any rest recently?",
#             "Want to talk about what made today tiring?"
#         ]
#     },

#     "happy": {
#         "patterns": [
#             "i am happy", "i feel good", "excited"
#         ],
#         "responses": [
#             "That’s really nice to hear. I’m glad you shared that."
#         ],
#         "follow_ups": [
#             "What made you feel this way?",
#             "Do you want to tell me more about it?",
#             "How long have you been feeling like this?"
#         ]
#     }
# }
