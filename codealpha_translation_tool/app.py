from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

LANGUAGES = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "ta": "Tamil",
    "kn": "Kannada",
    "ml": "Malayalam",
    "fr": "French",
    "es": "Spanish",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "ja": "Japanese",
    "ko": "Korean",
    "zh-CN": "Chinese (Simplified)",
    "ar": "Arabic",
    "ru": "Russian"
}

@app.route("/")
def home():
    return render_template("index.html", languages=LANGUAGES)

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    source = data.get("source", "en")
    target = data.get("target", "te")

    if not text:
        return jsonify({"error": "Please enter some text to translate."}), 400
    if source not in LANGUAGES or target not in LANGUAGES:
        return jsonify({"error": "Please select valid source and target languages."}), 400
    if source == target:
        return jsonify({"translation": text})

    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": f"{source}|{target}"},
            timeout=15
        )
        response.raise_for_status()
        result = response.json()

        if result.get("responseStatus") != 200:
            message = result.get("responseDetails") or "The translation service could not process this request."
            return jsonify({"error": message}), 502

        translated = result.get("responseData", {}).get("translatedText")
        if not translated:
            return jsonify({"error": "No translation was returned. Please try again."}), 502

        return jsonify({"translation": translated})

    except requests.Timeout:
        return jsonify({"error": "The translation service took too long. Please try again."}), 504
    except requests.RequestException:
        return jsonify({"error": "Could not connect to the translation service. Check your internet connection."}), 502

if __name__ == "__main__":
    app.run(debug=True)
