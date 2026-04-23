from flask import Flask, render_template, request, redirect, jsonify, flash, url_for
from pymongo import MongoClient, DESCENDING
from bson import ObjectId
from datetime import datetime
import sys

from models import Patient
from lru import LRUCache
from graph import Graph
from predict import predict_disease, assign_doctor, get_all_symptoms

app = Flask(__name__)
app.secret_key = "medios_secret_key_2026"

# ── MongoDB Connection ────────────────────────────────────────────────────────
print("🔌 Connecting to MongoDB at mongodb://localhost:27017/ ...")
try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=3000)
    client.server_info()
    print("✅ MongoDB connected — database: medios | collection: patients")
except Exception as e:
    print(f"\n❌ MongoDB is NOT running!\n   Error: {e}")
    print("\n👉 Start MongoDB first:")
    print("   Windows : mongod --dbpath \"C:\\data\\db\"")
    print("   Linux   : mongod")
    print("   Mac     : brew services start mongodb-community")
    print("\n   Then run:  python seed_db.py   (to create the database)")
    print("   Then run:  python app.py\n")
    sys.exit(1)

db           = client["medios"]
patients_col = db["patients"]

# ── DSA Modules ───────────────────────────────────────────────────────────────
cache = LRUCache(10)
g = Graph(5)
g.addEdge(0, 1); g.addEdge(1, 2); g.addEdge(2, 3); g.addEdge(3, 4)


# ── Helper: safely convert MongoDB doc to plain dict ─────────────────────────
def to_dict(doc):
    """Convert a MongoDB document to a JSON-safe plain dict."""
    d = dict(doc)
    d["id"]  = str(d["_id"])
    d["_id"] = str(d["_id"])
    return d


# ── DASHBOARD ─────────────────────────────────────────────────────────────────
@app.route("/")
def home():
    total = patients_col.count_documents({})

    pipeline_common = [
        {"$group": {"_id": "$disease", "count": {"$sum": 1}}},
        {"$sort": {"count": DESCENDING}},
        {"$limit": 1}
    ]
    common_result = list(patients_col.aggregate(pipeline_common))
    common = common_result[0]["_id"] if common_result else "N/A"

    pipeline_chart = [
        {"$group": {"_id": "$disease", "count": {"$sum": 1}}},
        {"$sort": {"count": DESCENDING}},
        {"$limit": 5}
    ]
    chart_data = [
        {"disease": r["_id"], "count": r["count"]}
        for r in patients_col.aggregate(pipeline_chart)
    ]

    pipeline_dept = [
        {"$match":  {"department": {"$ne": None}}},
        {"$group":  {"_id": "$department", "count": {"$sum": 1}}},
        {"$sort":   {"count": DESCENDING}},
        {"$limit":  6}
    ]
    dept_data = [
        {"dept": r["_id"], "count": r["count"]}
        for r in patients_col.aggregate(pipeline_dept)
    ]

    recent = [to_dict(r) for r in patients_col.find().sort("_id", DESCENDING).limit(5)]

    return render_template("home.html",
        total=total, common=common,
        chart_data=chart_data, dept_data=dept_data,
        recent=recent)


# ── REGISTER PATIENT ──────────────────────────────────────────────────────────
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name     = request.form.get("name", "").strip()
        age      = request.form.get("age", "").strip()
        symptoms = request.form.getlist("symptoms")

        # Basic validation
        if not name or not age:
            flash("Name and Age are required.", "error")
            return redirect("/register")

        try:
            age = int(age)
        except ValueError:
            flash("Age must be a number.", "error")
            return redirect("/register")

        disease, top3            = predict_disease(symptoms)
        doctor, department, icon = assign_doctor(disease)
        confidence = top3[0][1] if top3 else 0.0
        date = datetime.now().strftime("%Y-%m-%d")

        patient = Patient(name, age, disease, doctor, department)

        # Build document WITHOUT _id so MongoDB generates a clean one
        doc = {
            "name":       name,
            "age":        age,
            "disease":    disease,
            "doctor":     doctor,
            "department": department,
            "confidence": confidence,
            "date":       date
        }

        try:
            result = patients_col.insert_one(doc)
            # Verify insert was acknowledged
            if not result.acknowledged:
                raise Exception("Insert not acknowledged by MongoDB")
            print(f"✅ Inserted patient '{name}' → _id: {result.inserted_id}")
        except Exception as e:
            print(f"❌ MongoDB insert failed: {e}")
            flash(f"Database error: {e}", "error")
            return redirect("/register")

        cache.put(name, patient.get_info())

        return render_template("result.html",
            patient=patient.get_info(),
            confidence=confidence,
            top3=top3,
            icon=icon,
            date=date
        )

    symptoms = get_all_symptoms()
    return render_template("register.html", symptoms=symptoms)


# ── PATIENT RECORDS ───────────────────────────────────────────────────────────
@app.route("/patients")
def patients():
    search      = request.args.get("search", "")
    dept_filter = request.args.get("dept", "")

    query = {}
    if search:
        query["name"] = {"$regex": search, "$options": "i"}
    if dept_filter:
        query["department"] = dept_filter

    data  = [to_dict(r) for r in patients_col.find(query).sort("_id", DESCENDING)]
    depts = patients_col.distinct("department", {"department": {"$ne": None}})

    return render_template("patients.html", data=data, depts=depts,
                           search=search, dept_filter=dept_filter)


# ── DELETE PATIENT ────────────────────────────────────────────────────────────
@app.route("/delete/<string:pid>", methods=["POST"])
def delete_patient(pid):
    try:
        patients_col.delete_one({"_id": ObjectId(pid)})
        print(f"🗑️  Deleted patient _id: {pid}")
    except Exception as e:
        print(f"❌ Delete failed: {e}")
    return redirect("/patients")


# ── REST API ──────────────────────────────────────────────────────────────────
@app.route("/api/stats")
def api_stats():
    total = patients_col.count_documents({})
    pipeline = [
        {"$group": {"_id": "$disease", "count": {"$sum": 1}}},
        {"$sort": {"count": DESCENDING}}
    ]
    diseases = [{"disease": r["_id"], "count": r["count"]}
                for r in patients_col.aggregate(pipeline)]
    return jsonify({"total": total, "by_disease": diseases, "cache": cache.get_cache()})


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.json
    symptoms = data.get("symptoms", [])
    if not symptoms:
        return jsonify({"error": "No symptoms provided"}), 400
    disease, top3 = predict_disease(symptoms)
    doctor, dept, icon = assign_doctor(disease)
    return jsonify({
        "disease":      disease,
        "doctor":       doctor,
        "department":   dept,
        "confidence":   top3[0][1],
        "alternatives": [{"disease": d, "confidence": c} for d, c in top3[1:]]
    })


@app.route("/cache")
def cache_view():
    return jsonify({"recent": cache.get_cache()})


@app.route("/graph")
def graph_view():
    return jsonify({"BFS": g.BFS(0), "DFS": g.DFS(0)})


if __name__ == "__main__":
    app.run(debug=True)
