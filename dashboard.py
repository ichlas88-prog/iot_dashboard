from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

conn = sqlite3.connect('ecg_data.db', check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS ecg_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    voltage REAL,
    bpm REAL
);
""")
conn.commit()

@app.route("/")
def index():
    return render_template("dashboard.html")

@app.route("/store", methods=["POST"])
def store():
    data = request.json
    cursor.execute("INSERT INTO ecg_data (voltage, bpm) VALUES (?, ?)",
                   (data.get("voltage"), data.get("bpm")))
    conn.commit()
    return jsonify({"status": "saved"})

app.run(host="0.0.0.0", port=6000)
