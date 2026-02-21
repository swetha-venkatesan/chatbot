from flask import Flask, render_template, request, jsonify
from train import chatbot_response
from datetime import datetime

app = Flask(__name__)

# Store conversation history per session (in-memory)
conversation_history = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def get_bot_response():
    user_input = request.form.get('msg', '').strip()

    if not user_input:
        return jsonify({"error": "Empty message"}), 400

    bot_response = chatbot_response(user_input)

    entry = {
        "user": user_input,
        "bot": bot_response,
        "timestamp": datetime.now().strftime("%H:%M")
    }
    conversation_history.append(entry)

    return jsonify(conversation_history)

@app.route('/clear', methods=['POST'])
def clear_history():
    conversation_history.clear()
    return jsonify({"status": "cleared"})

@app.route('/history', methods=['GET'])
def get_history():
    return jsonify(conversation_history)

if __name__ == "__main__":
    app.run(debug=True)
