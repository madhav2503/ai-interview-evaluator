from flask import Flask, request, jsonify
import json
from flask_cors import CORS
from models.embedder import get_embedding
from scoring.similarity import semantic_similarity
from scoring.keyword_score import keyword_match_score
from scoring.length_score import length_score
from scoring.grammar_score import grammar_score
from explainability.explanation_ai import generate_explanation
import random

app = Flask(__name__)
CORS(app)

with open("data/questions.json") as f:
    QUESTIONS = json.load(f)

@app.route("/random-question", methods=["POST"])
def random_question():
    data = request.json
    selected_round = data.get("round")

    filtered_questions = [
        q for q in QUESTIONS if q["round"] == selected_round
    ]

    if not filtered_questions:
        return jsonify({"error": "No questions found for this round"}), 404

    question = random.choice(filtered_questions)

    return jsonify({
        "id": question["id"],
        "question": question["question"],
        "round": question["round"]
    })



@app.route("/evaluate", methods=["POST"])
def evaluate():
    data = request.json
    answer = data["answer"]
    q_index = data["question_id"]

    question = QUESTIONS[q_index]

    ans_emb = get_embedding(answer)
    exp_emb = get_embedding(question["expected_answer"])

    semantic = semantic_similarity(ans_emb, exp_emb)
    keyword = keyword_match_score(answer, question["keywords"])
    length = length_score(answer)
    grammar = grammar_score(answer)

    final_score = (
        semantic * 0.5 +
        keyword * 0.2 +
        length * 0.15 +
        grammar * 0.15
    ) * 100

    scores = {
    "semantic": float(round(semantic, 2)),
    "keyword": float(round(keyword, 2)),
    "length": float(round(length, 2)),
    "grammar": float(round(grammar, 2))
}

    explanation = generate_explanation(scores)

    return jsonify({
        "question": question["question"],
        "final_score" : float(round(final_score,2)),
        "breakdown": scores,
        "explanation": explanation
    })

@app.route("/questions", methods=["GET"])
def get_questions():
    return jsonify([
        {
            "id": q["id"],
            "question": q["question"],
            "round": q["round"]
        }
        for q in QUESTIONS
    ])

if __name__ == "__main__":
    app.run(debug=True)
