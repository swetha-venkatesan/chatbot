from flask import Flask, render_template, request, jsonify, session
from chatbot import chatbot_response
import chatbot as cb
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)  # For session support


@app.route("/")
def home():
    # Reset session state on page load
    cb.last_emotion = None
    cb.message_count = 0
    cb.crisis_flagged = False
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_response():
    user_msg = request.form.get("msg", "").strip()

    if not user_msg:
        return jsonify({"bot": "I'm here. Take your time — say whatever feels right. 💙"})

    if len(user_msg) > 500:
        return jsonify({"bot": "That's a lot to share — I want to hear it all. Could you start with the most important part?"}), 200

    bot_reply = chatbot_response(user_msg)

    # Include crisis flag in response so the frontend can show special UI
    return jsonify({
        "bot": bot_reply,
        "crisis": cb.crisis_flagged,
        "emotion": cb.last_emotion
    })


@app.route("/clear", methods=["POST"])
def clear_session():
    cb.last_emotion = None
    cb.message_count = 0
    cb.crisis_flagged = False
    return jsonify({"status": "cleared"})


if __name__ == "__main__":
    app.run(debug=True)














# from flask import Flask, render_template, request, jsonify
# from chatbot import chatbot_response

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/get", methods=["POST"])
# def get_response():
#     user_msg = request.form.get("msg")
#     bot_reply = chatbot_response(user_msg)
#     return jsonify({"bot": bot_reply})

# if __name__ == "__main__":
#     app.run(debug=True)
