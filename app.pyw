from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Load dataset
data = pd.read_csv("emails.csv")
data = data.dropna()  # Remove rows with missing values
data = data[data['text'].str.strip() != '']  # Remove empty text rows

X = data['text']
y = data['label']

# Convert text to numbers
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# Train model
model = MultinomialNB()
model.fit(X_vectorized, y)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""

    if request.method == "POST":
        message = request.form.get("message")

        if message:
            msg_vector = vectorizer.transform([message])
            result = model.predict(msg_vector)

            if result[0] == "spam":
                prediction = "🚨 Spam Email"
            else:
                prediction = "✅ Not Spam"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    import webbrowser
    webbrowser.open("http://127.0.0.1:5001")
    app.run(debug=True, port=5001)