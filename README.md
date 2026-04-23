# 🏥 MediOS — AI Hospital Management System (MongoDB Edition)

A full-stack Flask web app with Machine Learning disease prediction, now powered by **MongoDB**.

---

## 🗄️ Database: MongoDB

| Setting       | Value                        |
|---------------|------------------------------|
| Connection    | `mongodb://localhost:27017/` |
| Database name | `medios`                     |
| Collection    | `patients`                   |

Open **MongoDB Compass** and connect to `mongodb://localhost:27017/` to visually browse, query, and manage all patient records.

---

## 🚀 Quick Start

### Step 1 — Start MongoDB
Make sure MongoDB is running before launching the app.

- **Via MongoDB Compass**: Open Compass → Connect to `mongodb://localhost:27017/`
- **Via terminal (Linux/Mac)**: `mongod`
- **Via terminal (Windows)**: `mongod --dbpath "C:\data\db"`

### Step 2 — Run the app

**Linux / Mac:**
```bash
bash setup.sh
```

**Windows:**
```bat
setup.bat
```

**Or manually:**
```bash
pip install -r requirements.txt
python train_model.py      # only once
python app.py
```

Then open **http://127.0.0.1:5000**

---

## 📁 Project Structure
```
MediOS/
├── app.py              # Flask app — all routes use MongoDB
├── predict.py          # ML prediction engine (Random Forest)
├── models.py           # Patient data model
├── lru.py              # LRU Cache (DSA)
├── graph.py            # Graph BFS/DFS (DSA)
├── train_model.py      # Train & save ML model (run once)
├── requirements.txt    # Python dependencies (includes pymongo)
├── Training.csv        # ML training dataset (4920 samples)
├── Testing.csv         # ML test dataset
├── templates/          # HTML pages (Jinja2)
│   ├── home.html
│   ├── register.html
│   ├── patients.html
│   └── result.html
└── static/
    └── style.css
```

---

## ✨ What Changed (SQLite → MongoDB)

| Area             | Before (SQLite)                     | Now (MongoDB)                         |
|------------------|-------------------------------------|---------------------------------------|
| Driver           | `sqlite3` (built-in)                | `pymongo` 4.6+                        |
| Connection       | `sqlite3.connect("database.db")`    | `MongoClient("mongodb://localhost:27017/")` |
| Database         | `database.db` file                  | `medios` database in MongoDB          |
| Storage          | `patients` table (SQL rows)         | `patients` collection (BSON documents)|
| Insert           | `INSERT INTO patients ...`          | `patients_col.insert_one(doc)`        |
| Query / Filter   | `SELECT ... WHERE name LIKE ?`      | `find({"name": {"$regex": ...}})`     |
| Aggregation      | `GROUP BY disease ORDER BY COUNT`   | MongoDB Aggregation Pipeline          |
| Delete           | `DELETE FROM patients WHERE id=?`   | `delete_one({"_id": ObjectId(pid)})`  |
| Record IDs       | Integer auto-increment              | MongoDB `ObjectId` (24-char hex)      |
| Schema           | Fixed columns (ALTER TABLE needed)  | Flexible documents (schema-free)      |

---

## 🌐 Routes

| Route             | Description                                          |
|-------------------|------------------------------------------------------|
| `/`               | Dashboard — stats, charts, recent patients           |
| `/register`       | Register patient with AI diagnosis                   |
| `/patients`       | View / search / filter / delete all records          |
| `/delete/<id>`    | Delete patient by MongoDB ObjectId                   |
| `/api/stats`      | JSON — total count, disease breakdown                |
| `/api/predict`    | POST `{"symptoms":[...]}` → prediction               |
| `/cache`          | JSON — LRU Cache contents                            |
| `/graph`          | JSON — BFS/DFS traversal                             |

---

## 🔬 MongoDB Compass Tips

1. Connect to `mongodb://localhost:27017/`
2. Navigate to **medios** → **patients**
3. You can **browse**, **filter**, **edit**, and **delete** documents visually
4. Use the Aggregations tab to run custom analytics pipelines
