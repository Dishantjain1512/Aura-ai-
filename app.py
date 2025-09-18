from flask import Flask, request, jsonify
import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")

app = Flask(__name__)

@app.route("/")
def home():
    return "Aura AI backend is running!"

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={API_KEY}"

        headers = {"Content-Type": "application/json"}

        body = {
            "contents": [
                {"parts": [{"text": user_message}]}
            ]
        }

        response = requests.post(url, headers=headers, json=body)

        if response.status_code == 200:
            result = response.json()
            ai_reply = result["candidates"][0]["content"]["parts"][0]["text"]
            return jsonify({"reply": ai_reply})
        else:
            return jsonify({
                "error": f"API Error {response.status_code}: {response.text}"
            }), response.status_code

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)




