from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

# ---------------------------
# Flask Setup
# ---------------------------
app = Flask(__name__)
CORS(app)  # allow frontend requests

# ---------------------------
# Groq Client
# ---------------------------
# Read Groq API key from environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None

# ---------------------------
# AI Explanation Endpoint
# ---------------------------
@app.route("/explain", methods=["POST"])
def explain():
    try:
        if client is None:
            return jsonify({
                "explanation": "Server is missing GROQ_API_KEY configuration."
            }), 500

        data = request.get_json()

        complaint = data.get("complaint", "")
        vitals = data.get("vitals", "")

        # ---- Clinical prompt ----
        prompt = f"""
You are an emergency department doctor assisting another doctor.

Provide a concise clinical review for quick treatment decision.

Include:
• Key abnormal findings
• Possible medical risks
• Why urgency is required
• Suggested immediate attention

Do NOT repeat raw data values.

Complaint: {complaint}
Vitals: {vitals}

Provide clinical reasoning in 3–4 sentences.
"""

        # ---- Call Groq ----
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=150
        )

        explanation = response.choices[0].message.content.strip()

        return jsonify({"explanation": explanation})

    except Exception as e:
        print("SERVER ERROR:", e)

        return jsonify({
            "explanation": "AI explanation unavailable."
        }), 500


# ---------------------------
# Run server
# ---------------------------
if __name__ == "__main__":
    app.run(port=5050, debug=True)
