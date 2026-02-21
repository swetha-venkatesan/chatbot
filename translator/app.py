from flask import Flask, render_template, request, jsonify
from translator import translate_text, detect_language, get_supported_languages

app = Flask(__name__)


@app.route("/")
def home():
    languages = get_supported_languages()
    return render_template("index.html", languages=languages)


@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "").strip()
    source = data.get("source", "auto")
    target = data.get("target", "en")

    if not text:
        return jsonify({"error": "No text provided"}), 400
    if len(text) > 5000:
        return jsonify({"error": "Text too long (max 5000 characters)"}), 400

    result = translate_text(text, source, target)
    return jsonify(result)


@app.route("/detect", methods=["POST"])
def detect():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"error": "No text provided"}), 400

    result = detect_language(text)
    return jsonify(result)


@app.route("/languages", methods=["GET"])
def languages():
    return jsonify(get_supported_languages())


if __name__ == "__main__":
    app.run(debug=True)