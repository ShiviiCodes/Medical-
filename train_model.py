"""
train_model.py  —  Run this once before starting the app.
Trains a Random Forest on Training.csv and saves model artifacts.
"""

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import pickle
import os

BASE = os.path.dirname(os.path.abspath(__file__))

print("📂 Loading Training.csv ...")
df = pd.read_csv(os.path.join(BASE, "Training.csv"))
df.columns = df.columns.str.strip()

X = df.drop("prognosis", axis=1)
y = df["prognosis"].str.strip()

le = LabelEncoder()
y_enc = le.fit_transform(y)

print(f"✅ Dataset: {X.shape[0]} samples | {X.shape[1]} features | {len(le.classes_)} diseases")

print("🤖 Training Random Forest (100 trees) ...")
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X, y_enc)

# Quick accuracy check on Testing.csv
test_path = os.path.join(BASE, "Testing.csv")
if os.path.exists(test_path):
    df_test = pd.read_csv(test_path)
    df_test.columns = df_test.columns.str.strip()
    X_test = df_test.drop("prognosis", axis=1)
    # align columns
    for col in X.columns:
        if col not in X_test.columns:
            X_test[col] = 0
    X_test = X_test[X.columns]
    y_test = le.transform(df_test["prognosis"].str.strip())
    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"📊 Test Accuracy: {acc*100:.1f}%")

print("💾 Saving model artifacts ...")
with open(os.path.join(BASE, "model.pkl"), "wb") as f:
    pickle.dump(model, f)
with open(os.path.join(BASE, "encoder.pkl"), "wb") as f:
    pickle.dump(le, f)
with open(os.path.join(BASE, "features.pkl"), "wb") as f:
    pickle.dump(list(X.columns), f)

print("✅ Done! model.pkl, encoder.pkl, features.pkl saved.")
print("🚀 Now run:  python app.py")
