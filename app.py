from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
from PIL import Image
import io
import base64
import os

# Path for the model
base_dir = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(base_dir, 'optimized_waste_model.keras')

# Class names for the model
CLASS_NAMES = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

app = Flask(__name__)

# Load the model
model = tf.keras.models.load_model(MODEL_PATH)

@app.route('/')
def home():
    return render_template('index.html')

def preprocess_image(image_data):
    image = Image.open(io.BytesIO(image_data)).resize((224, 224)).convert('RGB')
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    image_data = base64.b64decode(data['image'].split(',')[1])
    img_array = preprocess_image(image_data)

    # Predict with the model
    prediction = model.predict(img_array)[0]
    label_index = np.argmax(prediction)
    label = CLASS_NAMES[label_index]
    confidence = float(round(100 * prediction[label_index], 2))

    return jsonify({'label': label, 'confidence': confidence})

if __name__ == '__main__':
    app.run(debug=True)