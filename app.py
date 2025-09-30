import os
import uuid
from flask import Flask, request, render_template, jsonify
from ultralytics import YOLO
import json
from livereload import Server

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"

# Load YOLO model
model = YOLO("model/best.pt")

# Load knowledge base from JSON file
try:
    with open("knowledge_base.json", "r") as f:
        knowledge_base = json.load(f)
except FileNotFoundError:
    knowledge_base = {}
    print("Warning: knowledge_base.json not found. Using empty knowledge base.")

@app.route("/")
def index():
    """Renders the main HTML page for the application."""
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Handles image upload, runs YOLO prediction, and returns disease information.
    This is the API endpoint the frontend JavaScript calls.
    """
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    # Ensure the upload folder exists
    if not os.path.exists(app.config["UPLOAD_FOLDER"]):
        os.makedirs(app.config["UPLOAD_FOLDER"])

    # Save uploaded image
    filename = str(uuid.uuid4()) + ".jpg"
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    try:
        # Run YOLO prediction
        results = model(filepath)

        # Get predicted class ID & name from the first result
        class_id = int(results[0].probs.top1)
        disease_name = results[0].names[class_id]

        # Fetch info from knowledge base
        disease_info = knowledge_base.get(disease_name, {
            "Cause": "Unknown",
            "Cure": ["No information available"]
        })

        return jsonify({
            "disease": disease_name,
            "cause": disease_info["Cause"],
            "treatments": disease_info["Cure"]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    server = Server(app.wsgi_app)
    server.watch('static/style.css')
    server.watch('templates/*.html')
    server.watch('app.py')
    server.watch('knowledge_base.json')
    server.watch('model/')
    server.serve(debug=True, port=5500)  # port fixed
