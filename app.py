
from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image
import os

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load trained model
model = tf.keras.models.load_model(
    'image_classifier_models.keras'
)

# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Prediction route
@app.route('/predict', methods=['POST'])
def predict():

    if 'file' not in request.files:
        return render_template(
            'index.html',
            error='Please upload an X-ray image.'
        )

    file = request.files['file']

    if file.filename == '':
        return render_template(
            'index.html',
            error='No image selected.'
        )

    allowed_extensions = {'png', 'jpg', 'jpeg'}

    extension = file.filename.rsplit('.', 1)[-1].lower()

    if extension not in allowed_extensions:
        return render_template(
            'index.html',
            error='Please upload JPG, JPEG, or PNG images.'
        )

    try:
        # Open uploaded image
        image = Image.open(file).convert('RGB')

        # Resize image to 256x256
        image = image.resize((256, 256))

        # Convert image to numpy array
        img_array = np.array(image)

        # Normalize image
        img_array = img_array / 255.0

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        # Predict
        prediction = model.predict(img_array, verbose=0)

        # Extract prediction value
        score = float(np.asarray(prediction).squeeze())

        # Classify
        if score > 0.5:
            result = 'PNEUMONIA'
            confidence = score * 100
        else:
            result = 'NORMAL'
            confidence = (1 - score) * 100

        # Save uploaded image
        filename = file.filename
        safe_filename = os.path.basename(filename)

        image_path = os.path.join(
            app.config['UPLOAD_FOLDER'],
            safe_filename
        )

        # Save original image
        original_image = Image.open(file).convert('RGB')
        original_image.save(image_path)

        return render_template(
            'index.html',
            prediction=result,
            confidence=round(confidence, 2),
            image_path=image_path.replace('\\', '/')
        )

    except Exception as e:
        return render_template(
            'index.html',
            error=f'Error processing image: {str(e)}'
        )


if __name__ == '__main__':
    app.run(debug=True)
