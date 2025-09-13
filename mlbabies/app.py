from flask import Flask, request, jsonify, render_template
import pandas as pd
import pickle
import os

app = Flask(__name__)

# Build absolute path for model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

# Load model once when app starts
with open(MODEL_PATH, "rb") as obj:
    model = pickle.load(obj)

# Debug info (optional)
print("Current working directory:", os.getcwd())
print("Model file exists:", os.path.exists(MODEL_PATH))


def get_cleaned_data(form_data):
    gestation = float(form_data['gestation'])
    parity = int(form_data['parity'])
    age = float(form_data['age'])
    height = float(form_data['height'])
    weight = float(form_data['weight'])
    smoke = float(form_data['smoke'])

    cleaned_data = {
        "gestation": [gestation],
        "parity": [parity],
        "age": [age],
        "height": [height],
        "weight": [weight],
        "smoke": [smoke]
    }
    return cleaned_data


@app.route('/', methods=['GET'])
def home():
    return render_template("index.html")


@app.route("/predict", methods=['POST'])
def get_prediction():
    baby_data_form = request.form
    baby_data_cleaned = get_cleaned_data(baby_data_form)
    baby_df = pd.DataFrame(baby_data_cleaned)

    # Use preloaded model
    prediction = model.predict(baby_df)
    prediction = round(float(prediction), 2)

    return render_template("index.html", prediction=prediction)


if __name__ == '__main__':
    app.run(debug=True)
