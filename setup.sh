#!/bin/bash
echo "=== MediOS Hospital System Setup (MongoDB) ==="
echo ""
echo "[1/4] Installing Python packages..."
pip install -r requirements.txt
echo ""
echo "[2/4] Training ML model (only needed once)..."
python3 train_model.py
echo ""
echo "─────────────────────────────────────────────────────"
echo "  STEP: Start MongoDB BEFORE continuing!"
echo "  Run in a separate terminal:  mongod"
echo "  OR open MongoDB Compass and connect."
echo "─────────────────────────────────────────────────────"
echo ""
read -p "Press ENTER once MongoDB is running..."
echo ""
echo "[3/4] Creating 'medios' database with sample data..."
python3 seed_db.py
echo ""
echo "[4/4] Launching app at http://127.0.0.1:5000"
python3 app.py
