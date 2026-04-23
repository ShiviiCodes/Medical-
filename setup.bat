@echo off
echo === MediOS Hospital System Setup (MongoDB) ===
echo.
echo [1/4] Installing Python packages...
pip install -r requirements.txt
echo.
echo [2/4] Training ML model...
python train_model.py
echo.
echo ---------------------------------------------------------
echo   STEP: Start MongoDB BEFORE continuing!
echo   Run in a new window:  mongod --dbpath "C:\data\db"
echo   OR open MongoDB Compass and click Connect.
echo ---------------------------------------------------------
echo.
pause
echo.
echo [3/4] Creating 'medios' database with sample data...
python seed_db.py
echo.
echo [4/4] Launching app at http://127.0.0.1:5000
python app.py
