import pandas as pd
import pickle
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import os

nltk.download('stopwords')
from nltk.corpus import stopwords

# Project root folder base path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "emails.csv")

data = pd.read_csv(DATA_PATH)

X = data["text"]
y = data["label"]

vectorizer = TfidfVectorizer(stop_words=stopwords.words('english'))
X_vec = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

# Save models
MODEL_PATH = os.path.join(BASE_DIR, "model", "phishing_model.pkl")
VEC_PATH = os.path.join(BASE_DIR, "model", "vectorizer.pkl")

pickle.dump(model, open(MODEL_PATH, "wb"))
pickle.dump(vectorizer, open(VEC_PATH, "wb"))

print("✅ Model trained successfully")
