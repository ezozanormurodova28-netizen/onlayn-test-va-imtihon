from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "grading-service"})

@app.route("/api/v1/grade-test", methods=["POST"])
def grade_test():
    data = request.get_json() or {}
    answers = data.get("answers", [])
    correct = data.get("correct", [])
    total = len(correct)
    score = sum(1 for a, c in zip(answers, correct) if str(a).strip().lower() == str(c).strip().lower())
    percent = round((score / total) * 100, 2) if total > 0 else 0
    return jsonify({
        "total_questions": total,
        "correct_answers": score,
        "percentage": percent,
        "passed": percent >= 60
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8001))
    app.run(host="0.0.0.0", port=port)
