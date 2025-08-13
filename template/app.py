import numpy as np
from flask import Flask,request,render_template
import pickle
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(base_dir, '..'))

flask_app = Flask(
    __name__,
    template_folder=base_dir,
    static_folder=os.path.join(project_root, 'static')
)

model_path = os.path.join(base_dir, 'model.pkl')
with open(model_path, 'rb') as f:
    model = pickle.load(f)

@flask_app.route("/")
def Home():
    return render_template("index.html")
@flask_app.route("/predict", methods=["POST"])
def predict():
    float_feature = [float(x) for x in request.form.values()]
    features = np.array([float_feature])
    prediction = model.predict(features)
    return render_template("index.html", prediction_text=f"The predicted crop is: {prediction[0]}")
if __name__ == "__main__":
    flask_app.run(debug=True)





