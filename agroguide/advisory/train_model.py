import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib

# Training data (you can expand this)
data = {

    "crop": [
        "cotton", "cotton", "cotton",
        "wheat", "wheat",
        "rice", "rice"
    ],

    "symptoms": [
        "yellow leaves",
        "leaf spots",
        "wilting",

        "yellow leaves",
        "brown spots",

        "yellow leaves",
        "leaf blast"
    ],

    "disease": [
        "Nitrogen Deficiency",
        "Fungal Infection",
        "Water Stress",

        "Nitrogen Deficiency",
        "Rust Disease",

        "Nitrogen Deficiency",
        "Blast Disease"
    ],

    "solution": [
        "Apply Urea fertilizer",
        "Spray Carbendazim fungicide",
        "Increase irrigation",

        "Apply nitrogen fertilizer",
        "Spray fungicide",

        "Apply nitrogen fertilizer",
        "Use Blast fungicide"
    ]
}

df = pd.DataFrame(data)

# Combine crop + symptoms
df["input"] = df["crop"] + " " + df["symptoms"]

# Convert text to numbers
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df["input"])

# Train model
model = MultinomialNB()
model.fit(X, df["disease"])

# Save model and vectorizer
joblib.dump(model, "advisory/model.pkl")
joblib.dump(vectorizer, "advisory/vectorizer.pkl")
joblib.dump(df, "advisory/data.pkl")

print("Model trained successfully!")