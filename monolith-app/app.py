from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)
GRADING_URL = os.environ.get("GRADING_SERVICE_URL", "http://127.0.0.1:8001/api/v1/grade-test")

TESTS = [
    {"id": 1, "title": "Bulutli texnologiyalar 1-imtihon", "questions": ["IaaS nima?", "Docker nima?"], "correct": ["infratuzilma", "konteyner"]}
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({"app": "Onlayn test va imtihon tizimi", "tests_count": len(TESTS)})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "monolith-app"})

@app.route("/api/v1/tests", methods=["GET"])
def get_tests():
    return jsonify([{"id": t["id"], "title": t["title"], "questions": t["questions"]} for t in TESTS])

@app.route("/api/v1/submit", methods=["POST"])
def submit_test():
    data = request.get_json() or {}
    test_id = data.get("test_id", 1)
    answers = data.get("answers", [])
    test = next((t for t in TESTS if t["id"] == test_id), None)
    if not test:
        return jsonify({"error": "Test topilmadi"}), 404
    resp = requests.post(GRADING_URL, json={"answers": answers, "correct": test["correct"]}, timeout=5)
    return jsonify({"test": test["title"], "result": resp.json()})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
