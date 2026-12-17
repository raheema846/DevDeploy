from flask import Flask, jsonify

app = Flask(__name__)

notes = [
    {"id": 1, "title": "Learn Git", "content": "Practice Git commands"},
    {"id": 2, "title": "Learn Docker", "content": "Build a Docker image"},
    {"id": 3, "title": "DevOps", "content": "Complete SkillMe Week 1"}
]

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevDeploy Notes API",
        "version": "1.0",
        "developer": "Raheema C"
    })

@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)