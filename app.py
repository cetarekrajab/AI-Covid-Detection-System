from flask import Flask, render_template, request
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

model = load_model("covid_model.h5")

classes = ['COVID', 'Normal', 'Lung_Opacity', 'Viral Pneumonia']

def predict(img_path):
    img = image.load_img(img_path, target_size=(224,224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = img_array / 255.0

    prediction = model.predict(img_array)
    return classes[np.argmax(prediction)]

@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        file = request.files['image']

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        result = predict(filepath)

        return render_template('result.html', name=name, result=result, img_path=filepath)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)