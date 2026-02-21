# from flask import Flask, request, render_template
# import pickle
# from sklearn.feature_extraction.text import CountVectorizer

# app = Flask(__name__)

# model = pickle.load(open("sentiment_model.pkl", "rb" ))
# vectorizer = pickle.load(open("vectorized.pkl", "rb" ))

# @app.route('/')
# def home():
#     return render_template('index.html')
# @app.route('/predict', methods=['POST'])
# def predict():
#     if request.method == 'POST':
#         if request.form['text']:
#             text = request.form['text']
#             text_vec=vectorizer.transform([text])
#             prediction = model.predict(text_vec)[0]
#             if prediction == 1:
#                 sentiment = "Positive"
#             elif prediction == 2:
#                 sentiment = "angry"
#             elif prediction == 0:
#                 sentiment = "Negative"
#             else:
#                 sentiment = "Neutral"

#     return render_template('index.html', prediction=sentiment)
       
# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# 1️⃣ Load trained model and vectorizer
model = pickle.load(open("sentiment_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorized.pkl", "rb"))

# 2️⃣ Home route — renders your HTML page
@app.route('/')
def home():
    return render_template('index.html')

# 3️⃣ Prediction route — runs when user submits text
@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get user input from form
        user_text = request.form['user_input']

        # Transform text to match model input format
        input_vector = vectorizer.transform([user_text])

        # Predict category
        prediction = model.predict(input_vector)[0]

        # Send result back to HTML
        return render_template('index.html', user_input=user_text, prediction=prediction)

# 4️⃣ Run the app
if __name__ == '__main__':
    app.run(debug=True)
