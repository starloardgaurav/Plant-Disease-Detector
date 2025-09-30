// from flask import jsonify

// @app.route("/analyze", methods=["POST"])
// def analyze():
//     file = request.files["image"]
//     if file:
//         filename = str(uuid.uuid4()) + ".jpg"
//         filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
//         file.save(filepath)

//         # Run YOLO prediction
//         results = model(filepath)
//         class_id = int(results[0].probs.top1)
//         disease_name = results[0].names[class_id]

//         # Fetch info from knowledge base
//         disease_info = knowledge_base.get(disease_name, {
//             "Cause": "Unknown",
//             "Cure": ["No information available"]
//         })

//         return jsonify({
//             "disease": disease_name,
//             "cause": disease_info["Cause"],
//             "treatments": disease_info["Cure"],
//             "image": filepath
//         })
//     return jsonify({"error": "No image uploaded"}), 400
