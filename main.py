from flask import Flask, request, jsonify
app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(ok=True)

@app.post("/generate")
def generate():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "Developer")
    return jsonify(message=f"Hello {name}", status="stub")
