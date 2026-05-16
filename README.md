# AI Covid Detection System

## Overview

This project is an AI-powered Covid Detection System developed using Flask, TensorFlow, and a pre-trained deep learning model. The application analyzes chest X-ray images and predicts whether the patient has COVID-19, Normal lungs, Lung Opacity, or Viral Pneumonia.

The system uses a trained TensorFlow/Keras model and provides a simple web interface for uploading chest X-ray images and viewing prediction results.

---

## Features

* Upload chest X-ray images
* AI-based lung disease prediction
* Flask web application
* TensorFlow/Keras model integration
* Real-time prediction results
* Image upload handling
* User-friendly interface

---

## Technologies Used

* Python
* Flask
* TensorFlow
* Keras
* NumPy
* HTML5
* CSS3

---

## Classes Predicted

* COVID
* Normal
* Lung Opacity
* Viral Pneumonia

---

## Project Structure

```bash id="a4x9mt"
AI-Covid-Detection-System/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── app.py
├── covid_model.h5
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── uploads/
│   └── images/
│
├── dataset/
│
└── screenshots/
```

---

## How to Run the Project

1. Install Python

2. Install required libraries:

```bash id="f7q2rv"
pip install flask tensorflow numpy pillow
```

3. Put all project files in the same folder.

4. Run:

```bash id="z8m1kp"
python app.py
```

5. Open your browser and run:

```bash id="v3n7ws"
http://127.0.0.1:5000
```

6. Upload a chest X-ray image and view the prediction result.

---

## Dataset

The dataset was downloaded from Kaggle and used to train the pre-trained deep learning model.

---

## Future Improvements

* Cloud deployment
* Better UI/UX
* Medical report generation
* Model accuracy improvements
* User authentication system

---

## Author

Tarek Rajab

---

## License

This project is licensed under the MIT License.
