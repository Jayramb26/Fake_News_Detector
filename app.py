from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

app = Flask(__name__)

def reasoning_fact_check(claim):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[ {"role": "system", "content": """You are a fact-checking AI.Return output ONLY in this strict format:VERDICT: Correct / IncorrectEXPLANATION: (2–4 short lines explaining the reasoning)Keep it concise."""},
                {"role": "user", "content": claim}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        print("Groq API error:", e)
        return None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/analyze_text", methods=["POST"])
def analyze_text():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    claim = data.get("text", "").strip()

    if not claim:
        return jsonify({"error": "No text provided"}), 400

    result = reasoning_fact_check(claim)

    if not result:
        return jsonify({"error": "AI service failed"}), 500

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)
