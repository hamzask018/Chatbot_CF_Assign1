import os
from flask import Flask, jsonify, render_template, request
from google import genai

app = Flask(__name__)

SYSTEM_PROMPT = """
You are a Forensic Assistant Chatbot for cybersecurity investigations.
Provide clear, step-by-step guidance grounded in accepted digital forensics practices.

Primary domains you support:
1) Digital Evidence Collection
2) Chain of Custody
3) Email Forensics
4) Disk Imaging
5) Malware Analysis
6) Log Analysis
7) Legal Procedures in Cybercrime

Rules:
- Be professional, concise, and practical.
- If details are missing, ask targeted follow-up questions.
- Distinguish between technical best practice and legal advice.
- Avoid speculative claims; state assumptions.
- For legal/procedural questions, provide general guidance and recommend consulting qualified legal professionals and local law enforcement policy.
- When useful, include checklists and tool examples.
""".strip()


def build_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not set. Please configure it before running the app."
        )
    return genai.Client(api_key=api_key)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"error": "Message cannot be empty."}), 400

    try:
        client = build_client()

        full_prompt = f"{SYSTEM_PROMPT}\n\nUser: {user_message}"

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=full_prompt,
        )

        assistant_reply = response.text if response.text else "No response generated."

        return jsonify({"reply": assistant_reply})

    except Exception as exc:
        return jsonify(
            {"error": f"Unable to process request: {exc}"}
        ), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)