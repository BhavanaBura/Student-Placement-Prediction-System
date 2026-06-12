from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(
    open("model.pkl", "rb")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    vals = [[
        float(request.form["cgpa"]),
        float(request.form["coding_skills"]),
        float(request.form["dsa_score"]),
        float(request.form["aptitude_score"]),
        float(request.form["communication_skills"]),
        int(request.form["internships"]),
        int(request.form["certifications"])
    ]]

    pred = model.predict(np.array(vals))[0]
    prob = model.predict_proba(np.array(vals))[0][1]

    if pred == 1:
        result = f"Likely to be Placed ({prob*100:.2f}%)"
    else:
        result = f"Low Placement Chance ({(1-prob)*100:.2f}%)"

    return render_template(
        "index.html",
        prediction_text=result
    )

if __name__ == "__main__":
    app.run(debug=True)