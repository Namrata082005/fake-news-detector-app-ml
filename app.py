from flask import *
from pickle import load

# load trained model
f = open("model.pkl", "rb")
model = load(f)
f.close()

# load vectorizer
f = open("vectorizer.pkl", "rb")
vectorizer = load(f)
f.close()

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():

    if request.method == "POST":

        title = request.form.get("title")

        # convert title into vector
        title_vector = vectorizer.transform([title])

        # prediction
        prediction = model.predict(title_vector)[0]

        if prediction == 0:
            msg = "⚠️ This News is FAKE"
        else:
            msg = "✅ This News is REAL"

        return render_template("home.html", msg=msg)

    else:
        return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=True)