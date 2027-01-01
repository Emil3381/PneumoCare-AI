🩺 Chest X-ray Pneumonia Classification Using Deep Learning
📌 Project Description

This project is a Deep Learning-based web application that classifies chest X-ray images into two categories: NORMAL and PNEUMONIA using a Convolutional Neural Network (CNN).

The application is developed using TensorFlow and Keras for deep learning model development and Flask for building an interactive web application.

Users can upload a chest X-ray image through the web interface, and the trained CNN model processes the image and predicts the corresponding class. The prediction result and model score are displayed directly on the webpage.

This project demonstrates how Deep Learning and Computer Vision can be integrated into a web application for educational medical image classification.

🎯 Project Objectives
Develop a CNN-based chest X-ray image classification model.
Classify chest X-ray images into NORMAL and PNEUMONIA categories.
Build a user-friendly web application using Flask.
Enable users to upload X-ray images and receive predictions.
Integrate a trained TensorFlow/Keras model with a Flask backend.
🛠️ Technologies Used
Technology	Purpose
Python 3.12.10	Programming language
TensorFlow	Deep Learning framework
Keras	CNN model development
OpenCV	Image processing during model development
NumPy	Numerical operations
Matplotlib	Image visualization
Flask	Web application development
HTML5	Frontend structure
CSS3	Frontend styling
JavaScript	Image preview
📂 Dataset

The project uses the Chest X-ray dataset containing two main categories:

NORMAL
PNEUMONIA

Dataset directory:

text
chest_xray/
├── train/
│   ├── NORMAL/
│   └── PNEUMONIA/
├── test/
│   ├── NORMAL/
│   └── PNEUMONIA/
└── val/
    ├── NORMAL/
    └── PNEUMONIA/

⚙️ Project Workflow
Collect and load chest X-ray images.
Preprocess the images.
Resize images to 256 × 256 pixels.
Normalize pixel values between 0 and 1.
Train a CNN model using TensorFlow/Keras.
Save the trained model in .keras format.
Load the trained model into the Flask application.
Allow users to upload chest X-ray images.
Predict whether the uploaded image belongs to NORMAL or PNEUMONIA.
Display the prediction result and score on the webpage.
📁 Project Structure
text
chest_xray_flask/
│
├── app.py
├── image_classifier_models.keras
├── requirements.txt
├── README.md
│
├── venv/
│
├── static/
│   └── uploads/
│
└── templates/
    └── index.html

🚀 Installation and Setup
1. Clone the repository
bash
git clone https://github.com/your-username/chest-xray-pneumonia-classification.git

2. Navigate to the project directory
bash
cd chest-xray-pneumonia-classification

3. Create a virtual environment using Python 3.12.10
bash
py -3.12 -m venv venv

4. Activate the virtual environment

For Windows:

bash
venv\Scripts\activate

5. Upgrade pip
bash
python -m pip install --upgrade pip

6. Install dependencies
bash
pip install -r requirements.txt

7. Run the Flask application
bash
python app.py

8. Open in browser
text
http://127.0.0.1:5000

🖥️ Web Application Features
Simple and user-friendly interface.
Upload chest X-ray images in JPG, JPEG, and PNG formats.
Preview uploaded X-ray images.
Automatic image preprocessing.
CNN-based image classification.
Prediction results: NORMAL or PNEUMONIA.
Display model score on the results page.
🔮 Future Enhancements
Add Grad-CAM visualization to highlight image regions influencing predictions.
Improve the web interface with a modern medical dashboard.
Add prediction history.
Support additional chest X-ray classifications.
Evaluate the model using accuracy, precision, recall, F1-score, and confusion matrix.
Deploy the application to a cloud platform.
⚠️ Disclaimer

This project is developed for educational and research purposes only. The model predictions are not medical diagnoses and should not be used as a substitute for professional medical evaluation. Always consult a qualified healthcare professional.

👨‍💻 Author

Your Name

GitHub: https://github.com/your-username

⭐ If you find this project useful, consider giving
