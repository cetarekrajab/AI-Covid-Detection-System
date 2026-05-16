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

```bash id="q8r2tw"
AI-Covid-Detection-System/
│
├── README.md
├── LICENSE
├── .gitignore
│
├── app.py
├── covid_model.h5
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

```bash id="m4v7zp"
pip install flask tensorflow numpy pillow
```

3. Put all project files in the same folder.

4. Run:

```bash id="n9x3ql"
python app.py
```

5. Open your browser and run:

```bash id="t2k8ws"
http://127.0.0.1:5000
```

6. Upload a chest X-ray image and view the prediction result.

---

## Dataset

The model was trained using the COVID-19 Radiography Database, which contains chest X-ray images for:

* COVID-19
* Normal
* Lung Opacity
* Viral Pneumonia

Dataset statistics:

* 3616 COVID-19 images
* 10,192 Normal images
* 6012 Lung Opacity images
* 1345 Viral Pneumonia images

All images are in PNG format with a resolution of 299×299 pixels.

The dataset was created by researchers from:

* Qatar University
* University of Dhaka
* Collaborating institutions from Pakistan and Malaysia

Dataset sources include:

* Kaggle
* RSNA
* GitHub repositories
* Medical imaging databases
* Published research papers

The dataset was used for training and testing the deep learning model for chest X-ray classification.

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
