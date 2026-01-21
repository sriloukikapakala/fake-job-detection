from flask import Flask, render_template, request

app = Flask(__name__)

def predict_job(text):
    fake_words = ["fee", "registration", "money", "pay", "deposit", "whatsapp"]
    for word in fake_words:
        if word in text.lower():
            return "❌ Fake Job"
    return "✅ Genuine Job"

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = ""
    if request.method == "POST":
        job_desc = request.form["job_desc"]
        prediction = predict_job(job_desc)

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
