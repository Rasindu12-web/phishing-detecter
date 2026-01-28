# 🛡️ Phishing Email Detector

A Machine Learning based phishing email detection system built with Python, NLP, Scikit‑Learn, and Flask.  
This web application analyzes email message content and predicts whether the email is **Phishing** or **Legitimate**.

##  Features
 NLP text preprocessing with TF‑IDF
 Logistic Regression classification model
 Flask Web Interface
 REST API endpoint for predictions
 Simple and clean UI

##  How It Works
 User pastes an email message into the web app.
 The system processes the text using NLP techniques.
The trained ML model predicts the result.
 Output is shown as **Phishing** or **Legit**.

##  Tech Stack
 Python  
 Flask  
 Scikit‑Learn  
 NLTK  
 HTML / CSS  

## ▶️ Run Project
```bash
pip install -r requirements.txt
python model/train_model.py
python app.py
