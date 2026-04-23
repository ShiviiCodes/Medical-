import pickle
import numpy as np
import pandas as pd
import os

BASE = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE, 'model.pkl'), 'rb') as f:
    model = pickle.load(f)
with open(os.path.join(BASE, 'encoder.pkl'), 'rb') as f:
    encoder = pickle.load(f)
with open(os.path.join(BASE, 'features.pkl'), 'rb') as f:
    features = pickle.load(f)

DOCTOR_MAP = {
    "Fungal infection": ("Dr. Priya Sharma", "Dermatology", "🧫"),
    "Allergy": ("Dr. Arun Khan", "Allergy & Immunology", "🤧"),
    "GERD": ("Dr. Nita Patel", "Gastroenterology", "🫁"),
    "Chronic cholestasis": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Drug Reaction": ("Dr. Sunita Mehta", "General Medicine", "💊"),
    "Peptic ulcer diseae": ("Dr. Nita Patel", "Gastroenterology", "🫁"),
    "AIDS": ("Dr. Vikram Singh", "Infectious Disease", "🔬"),
    "Diabetes ": ("Dr. Anita Verma", "Endocrinology", "🩸"),
    "Gastroenteritis": ("Dr. Nita Patel", "Gastroenterology", "🫁"),
    "Bronchial Asthma": ("Dr. Ravi Joshi", "Pulmonology", "🫁"),
    "Hypertension ": ("Dr. Mohan Das", "Cardiology", "❤️"),
    "Migraine": ("Dr. Kavya Mehta", "Neurology", "🧠"),
    "Cervical spondylosis": ("Dr. Arjun Bose", "Orthopedics", "🦴"),
    "Paralysis (brain hemorrhage)": ("Dr. Kavya Mehta", "Neurology", "🧠"),
    "Jaundice": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Malaria": ("Dr. Vikram Singh", "Infectious Disease", "🔬"),
    "Chicken pox": ("Dr. Priya Sharma", "Dermatology", "🧫"),
    "Dengue": ("Dr. Vikram Singh", "Infectious Disease", "🔬"),
    "Typhoid": ("Dr. Vikram Singh", "Infectious Disease", "🔬"),
    "hepatitis A": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Hepatitis B": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Hepatitis C": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Hepatitis D": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Hepatitis E": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Alcoholic hepatitis": ("Dr. Ramesh Gupta", "Hepatology", "🫀"),
    "Tuberculosis": ("Dr. Ravi Joshi", "Pulmonology", "🫁"),
    "Common Cold": ("Dr. Sunita Mehta", "General Medicine", "💊"),
    "Pneumonia": ("Dr. Ravi Joshi", "Pulmonology", "🫁"),
    "Dimorphic hemmorhoids(piles)": ("Dr. Nita Patel", "Gastroenterology", "🫁"),
    "Heart attack": ("Dr. Mohan Das", "Cardiology", "❤️"),
    "Varicose veins": ("Dr. Arjun Bose", "Orthopedics", "🦴"),
    "Hypothyroidism": ("Dr. Anita Verma", "Endocrinology", "🩸"),
    "Hyperthyroidism": ("Dr. Anita Verma", "Endocrinology", "🩸"),
    "Hypoglycemia": ("Dr. Anita Verma", "Endocrinology", "🩸"),
    "Osteoarthristis": ("Dr. Arjun Bose", "Orthopedics", "🦴"),
    "Arthritis": ("Dr. Arjun Bose", "Orthopedics", "🦴"),
    "(vertigo) Paroymsal  Positional Vertigo": ("Dr. Kavya Mehta", "Neurology", "🧠"),
    "Acne": ("Dr. Priya Sharma", "Dermatology", "🧫"),
    "Urinary tract infection": ("Dr. Deepa Rao", "Urology", "🔬"),
    "Psoriasis": ("Dr. Priya Sharma", "Dermatology", "🧫"),
    "Impetigo": ("Dr. Priya Sharma", "Dermatology", "🧫"),
}

def predict_disease(symptom_list):
    """Predict disease using trained ML model from symptom list."""
    input_dict = {f: 0 for f in features}
    for sym in symptom_list:
        sym_clean = sym.strip().lower().replace(' ', '_')
        for feat in features:
            if feat.strip().lower().replace(' ', '_') == sym_clean:
                input_dict[feat] = 1
                break
    df = pd.DataFrame([input_dict])
    proba = model.predict_proba(df)[0]
    top3_idx = np.argsort(proba)[::-1][:3]
    top3 = [(encoder.classes_[i], round(float(proba[i]) * 100, 1)) for i in top3_idx]
    return top3[0][0], top3

def assign_doctor(disease):
    info = DOCTOR_MAP.get(disease.strip(), ("Dr. Suresh Verma", "General Medicine", "💊"))
    return info[0], info[1], info[2]

def get_all_symptoms():
    return [f.replace('_', ' ').replace('.1','').strip() for f in features]
