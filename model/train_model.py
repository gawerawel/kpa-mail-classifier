import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET = BASE_DIR / "dataset" / "spamassassin_sample.csv"
MODEL = BASE_DIR / "email_model.pkl"

print("Loading dataset...")

data = pd.read_csv(DATASET)

X = data["text"]
y = data["label"]

print("Training model...")

pipeline = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            stop_words="english",
            lowercase=True
        )
    ),

    (
        "classifier",
        MultinomialNB()
    )
])

pipeline.fit(X, y)

joblib.dump(
    pipeline,
    MODEL
)

print("Model trained successfully")
print("Saved to:", MODEL)