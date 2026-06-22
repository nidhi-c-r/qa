from flask import Flask, render_template, request, jsonify
import json
import re

app = Flask(__name__)

# Load Q&A data from local JSON file (no internet needed)
with open("qa_data.json", "r") as f:
    qa_data = json.load(f)


def preprocess(text):
    """Clean and normalize user input for matching."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)  # remove punctuation
    text = re.sub(r"\s+", " ", text)     # collapse multiple spaces
    return text


def get_answer(user_question):
    """Search Q&A dictionary and return best match."""
    cleaned = preprocess(user_question)

    # Step 1: Exact match
    if cleaned in qa_data:
        return qa_data[cleaned], "exact"

    # Step 2: Keyword match (partial)
    for stored_question in qa_data:
        if cleaned in stored_question or stored_question in cleaned:
            return qa_data[stored_question], "partial"

    # Step 3: Word overlap match
    user_words = set(cleaned.split())
    best_match = None
    best_score = 0

    for stored_question in qa_data:
        stored_words = set(stored_question.split())
        overlap = len(user_words & stored_words)
        if overlap > best_score:
            best_score = overlap
            best_match = stored_question

    # Only return if at least 2 words overlap
    if best_score >= 2:
        return qa_data[best_match], "keyword"

    return "Sorry, I don't have an answer for that question yet.", "no_match"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "").strip()

    if not question:
        return jsonify({"answer": "Please type a question.", "match_type": "none"})

    answer, match_type = get_answer(question)
    return jsonify({"answer": answer, "match_type": match_type})


if __name__ == "__main__":
    # debug=False for clean demo; host=127.0.0.1 means local only (offline)
    app.run(debug=False, host="127.0.0.1", port=5000)
