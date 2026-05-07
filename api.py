from flask import Flask, request, jsonify
from flask_cors import CORS  # Import indispensable
import numpy as np
import os
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.xception import preprocess_input
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)  # Active le partage de ressources entre serveurs

# --- CONFIGURATION ---
MODEL_PATH = "xception_radiotherapy_model.h5"
model = load_model(MODEL_PATH)
CLASS_NAMES = ['Covid-19', 'Normal', 'Pneumonie', 'Tuberculose']

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def predict_image(img_path):
    img = image.load_img(img_path, target_size=(299, 299))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)

    predictions = model.predict(img_array)
    predicted_class = CLASS_NAMES[np.argmax(predictions)]
    accuracy = float(np.max(predictions))  # Convertir en float standard pour le JSON

    return predicted_class, round(accuracy * 100, 2)


# Route API pure
@app.route('/api/predict', methods=['POST'])
def predict_api():
    if 'file' not in request.files:
        return jsonify({"error": "Aucun fichier trouvé"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Nom de fichier vide"}), 400

    if file:
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)

        try:
            label, confidence = predict_image(file_path)

            # On renvoie uniquement des données JSON
            return jsonify({
                "status": "success",
                "prediction": {
                    "label": label,
                    "accuracy": confidence,
                    "image_name": filename
                }
            })
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == '__main__':
    # On tourne sur le port 5000 par défaut
    app.run(host='0.0.0.0', port=5000, debug=True)