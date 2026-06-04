from flask import Flask, request, jsonify
from flask_cors import CORS

from chatbot import get_response
from db import save_chat

# ---------------- IMPORTANT ----------------
app = Flask(__name__)
CORS(app)


# ---------------- ROUTE ----------------
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data.get("message")

    result = get_response(user_message)

    save_chat(user_message, result["answer"])

    return jsonify(
        {
            "answer": result["answer"],
            "confidence": result["confidence"],
            "source": result.get("source", "faq"),
        }
    )


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)
