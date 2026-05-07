from flask import Flask, request, render_template, url_for
import numpy as np
import os

# TensorFlow / Keras
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.xception import preprocess_input

# Sécurité et utilitaires
from werkzeug.utils import secure_filename

app = Flask(__name__)

# --- CONFIGURATION ---
MODEL_PATH = "xception_radiotherapy_model.h5"
# Chargement du modèle au démarrage
if os.path.exists(MODEL_PATH):
    model = load_model(MODEL_PATH)
else:
    print(f"ERREUR : Le fichier {MODEL_PATH} est introuvable !")

CLASS_NAMES = ['Covid-19', 'Normal', 'Pneumonie', 'Tuberculose']

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# --- FONCTION DE PRÉDICTION ---
def predict_image(img_path):
    # Xception utilise par défaut une taille de 299x299
    img = image.load_img(img_path, target_size=(299, 299))

    # Conversion de l'image en tableau numpy
    img_array = image.img_to_array(img)

    # Ajout d'une dimension (batch size) -> (1, 299, 299, 3)
    img_array = np.expand_dims(img_array, axis=0)

    # Prétraitement spécifique à Xception (indispensable pour la précision)
    # Cela met les pixels dans l'intervalle [-1, 1]
    img_array = preprocess_input(img_array)

    # Prédiction
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])  # Optionnel selon l'entraînement de votre modèle

    predicted_class = CLASS_NAMES[np.argmax(predictions)]
    accuracy = round(100 * np.max(predictions), 2)

    return predicted_class, accuracy


# --- ROUTES ---
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def upload_file():
    # Vérifier si un fichier a été envoyé
    if 'file' not in request.files:
        return "Erreur : Pas de fichier dans la requête", 400

    file = request.files['file']

    # Vérifier si le nom de fichier est vide
    if file.filename == '':
        return "Erreur : Aucun fichier sélectionné", 400

    if file:
        # Sécuriser le nom du fichier (évite les injections de chemin)
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        # Enregistrer le fichier
        file.save(file_path)

        # Lancer la prédiction
        try:
            predicted_class, accuracy = predict_image(file_path)

            # Renvoyer les résultats au template
            return render_template(
                'result.html',
                filename=filename,
                label=predicted_class,
                accuracy=accuracy
            )
        except Exception as e:
            return f"Erreur lors de l'analyse de l'image : {str(e)}", 500


if __name__ == '__main__':
    app.run(debug=True)