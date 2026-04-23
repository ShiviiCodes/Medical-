"""
seed_db.py  —  Run this ONCE to create the 'medios' database
               and insert sample patient records in MongoDB.

Usage:
    python seed_db.py        (Linux/Mac)
    python seed_db.py        (Windows)

After running, open MongoDB Compass at mongodb://localhost:27017/
and you will see:  medios  →  patients
"""

from pymongo import MongoClient
from datetime import datetime

# ── Connect ───────────────────────────────────────────────────────────────────
print("🔌 Connecting to MongoDB at mongodb://localhost:27017/ ...")
try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=3000)
    client.server_info()   # triggers actual connection — raises if MongoDB not running
    print("✅ Connected to MongoDB successfully!\n")
except Exception as e:
    print(f"❌ Could not connect to MongoDB: {e}")
    print("\n👉 Make sure MongoDB is running:")
    print("   Windows : mongod --dbpath \"C:\\data\\db\"")
    print("   Linux   : mongod")
    print("   Mac     : brew services start mongodb-community")
    exit(1)

# ── Select DB & Collection ────────────────────────────────────────────────────
db           = client["medios"]       # creates database 'medios'
patients_col = db["patients"]         # creates collection 'patients'

# ── Clear existing seed data (optional, comment out to keep old records) ──────
existing = patients_col.count_documents({})
if existing > 0:
    print(f"ℹ️  Collection already has {existing} record(s). Skipping seed.")
    print("   Database 'medios' is ready. Open MongoDB Compass to verify.")
    exit(0)

# ── Sample Patient Records ────────────────────────────────────────────────────
sample_patients = [
    {
        "name":       "Rahul Sharma",
        "age":        34,
        "disease":    "Fungal infection",
        "doctor":     "Dr. Priya Sharma",
        "department": "Dermatology",
        "confidence": 92.0,
        "date":       "2026-04-01"
    },
    {
        "name":       "Priya Patel",
        "age":        28,
        "disease":    "Migraine",
        "doctor":     "Dr. Kavya Mehta",
        "department": "Neurology",
        "confidence": 87.5,
        "date":       "2026-04-03"
    },
    {
        "name":       "Amit Singh",
        "age":        45,
        "disease":    "Hypertension ",
        "doctor":     "Dr. Mohan Das",
        "department": "Cardiology",
        "confidence": 95.0,
        "date":       "2026-04-05"
    },
    {
        "name":       "Sunita Verma",
        "age":        52,
        "disease":    "Diabetes ",
        "doctor":     "Dr. Anita Verma",
        "department": "Endocrinology",
        "confidence": 89.0,
        "date":       "2026-04-07"
    },
    {
        "name":       "Rohan Gupta",
        "age":        22,
        "disease":    "Allergy",
        "doctor":     "Dr. Arun Khan",
        "department": "Allergy & Immunology",
        "confidence": 78.0,
        "date":       "2026-04-10"
    },
    {
        "name":       "Neha Joshi",
        "age":        38,
        "disease":    "Tuberculosis",
        "doctor":     "Dr. Ravi Joshi",
        "department": "Pulmonology",
        "confidence": 91.0,
        "date":       "2026-04-12"
    },
    {
        "name":       "Vikram Rao",
        "age":        60,
        "disease":    "Arthritis",
        "doctor":     "Dr. Arjun Bose",
        "department": "Orthopedics",
        "confidence": 84.0,
        "date":       "2026-04-14"
    },
    {
        "name":       "Kavita Nair",
        "age":        31,
        "disease":    "Dengue",
        "doctor":     "Dr. Vikram Singh",
        "department": "Infectious Disease",
        "confidence": 96.0,
        "date":       "2026-04-16"
    },
]

# ── Insert ────────────────────────────────────────────────────────────────────
result = patients_col.insert_many(sample_patients)
print(f"✅ Inserted {len(result.inserted_ids)} sample patients into 'medios.patients'\n")

# ── Summary ───────────────────────────────────────────────────────────────────
print("📊 Database Summary:")
print(f"   Database   : medios")
print(f"   Collection : patients")
print(f"   Documents  : {patients_col.count_documents({})}")
print()
print("🔍 Open MongoDB Compass:")
print("   URL      →  mongodb://localhost:27017/")
print("   Database →  medios")
print("   Table    →  patients")
print()
print("🚀 Now run the app:  python app.py")
