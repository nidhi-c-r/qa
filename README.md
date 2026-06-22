# Robo Assistant — Phase 1 (Offline Chatbot)

## What this is
A fully offline Q&A chatbot with 10 predefined question-answer pairs.
No internet required to run. Uses Flask as a local web server.

## Project Structure
```
phase1_chatbot/
├── app.py              # Flask backend + matching logic
├── qa_data.json        # 10 Q&A pairs (your knowledge base)
├── requirements.txt    # Python dependencies
└── templates/
    └── index.html      # Chat UI
```

## Setup (do this once, internet needed only here)
```
pip install -r requirements.txt
```

## Run (no internet needed from here)
```
python app.py
```
Then open your browser and go to:
```
http://127.0.0.1:5000
```

## To add/edit questions
Open `qa_data.json` and add entries in this format:
```json
{
  "your question here": "your answer here"
}
```
All keys must be lowercase.

## How matching works (3 levels)
1. Exact match    — user types question exactly as stored
2. Partial match  — user input is contained within a stored question or vice versa
3. Keyword match  — at least 2 words overlap between user input and stored question

If none match → returns "I don't have an answer for that question yet."

## Offline proof
Turn off WiFi completely, run `python app.py`, open the browser — it still works.
Flask runs on localhost (your own machine), not the internet.
