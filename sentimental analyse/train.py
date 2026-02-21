# import pandas as pd

# from sklearn.feature_extraction.text import CountVectorizer
# from sklearn.naive_bayes import MultinomialNB
# import pickle

# text=["awesome","happy to hear","glad to hear your news","go to hell man"]
# label=[1,1,1,0]
# # 0- negative,
# # 1- positive
# vectorizer = CountVectorizer()
# X = vectorizer.fit_transform(text)

# model = MultinomialNB()
# model.fit(X,label)

# pickle.dump(model,open("sentiment_model.pkl","wb"))
# pickle.dump(vectorizer,open("vectorized.pkl","wb"))


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import pickle

# 1️⃣ Load the dataset
data = pd.read_csv("D:/Appro_Project_1(image_classification)/nlp/dataset/sentiment-analysis-for-mental-health-Combined%20Data.csv")

# data = pd.read_csv("D:\Appro_Project_1(image_classification)\nlp\dataset\sentiment-analysis-for-mental-health-Combined%20Data.csv")

# 2️⃣ Clean up
data = data.dropna(subset=['statement', 'status'])
data = data.rename(columns={"statement": "text", "status": "label"})

# 3️⃣ Split data into training & testing sets
X_train, X_test, y_train, y_test = train_test_split(
    data['text'], data['label'], test_size=0.2, random_state=42
)

# 4️⃣ Convert text to numerical form
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 5️⃣ Train a classification model
model = LogisticRegression(max_iter=200)
model.fit(X_train_vec, y_train)

# 6️⃣ Evaluate
y_pred = model.predict(X_test_vec)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# 7️⃣ Save model & vectorizer
pickle.dump(model, open("sentiment_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorized.pkl", "wb"))

print("\n✅ Model training complete! Saved as 'sentiment_model.pkl' and 'vectorized.pkl'.")
