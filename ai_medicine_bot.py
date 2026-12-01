from pyswip import Prolog
from flask import Flask, request, jsonify, render_template
import os
import random
import re
import sqlite3
from datetime import datetime

app = Flask(__name__)
prolog = Prolog()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "medicine.db")
prolog.consult(os.path.join(BASE_DIR, "med_knowledge.pl"))

# Symptoms become Prolog atoms, so only allow simple words (letters, digits, "_").
# "Sore throat" -> sore_throat. Anything else is rejected instead of being pasted
# into the Prolog query (which would let a user run arbitrary Prolog).
SYMPTOM_RE = re.compile(r"^[a-z][a-z0-9_]{0,40}$")

def to_atom(text):
    atom = re.sub(r"[\s-]+", "_", text.strip().lower())
    return atom if SYMPTOM_RE.match(atom) else None

# Mock function to simulate buying medicine
def buy_medicine_online(medicine):
    stores = ['Amazon', 'HealthKart', 'LocalPharma']
    return {
        'medicine': medicine,
        'price': f"${random.randint(5, 20)}",
        'store': random.choice(stores),
        'link': f"https://lifepharmacy.com/search?q={medicine}"
    }

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symptoms TEXT,
            medicine TEXT,
            score INTEGER,
            price TEXT,
            store TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def recommend():
    raw = [s for s in request.form.getlist('symptoms') if s.strip()]
    symptoms = [to_atom(s) for s in raw]

    if not symptoms:
        return jsonify({'message': 'Please provide at least one symptom'}), 400
    if None in symptoms:
        return jsonify({'message': 'Symptoms may only contain letters, numbers and spaces'}), 400

    symptoms = list(dict.fromkeys(symptoms))  # drop repeats, keep order
    results = list(prolog.query(f"recommend_medicines([{','.join(symptoms)}], Medicine, Score)"))
    if not results:
        return jsonify({'message': 'No medicine found'}), 404

    sorted_results = sorted(results, key=lambda x: x['Score'], reverse=True)[:7]
    recommendations = []

    # Open DB connection
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    for res in sorted_results:
        med = res["Medicine"]
        score = res["Score"]
        purchase = buy_medicine_online(med)
        purchase["score"] = score
        recommendations.append(purchase)

        # Save to database
        c.execute('''
            INSERT INTO logs (symptoms, medicine, score, price, store, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            ", ".join(symptoms),
            med,
            score,
            purchase["price"],
            purchase["store"],
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

    conn.commit()
    conn.close()

    return jsonify(recommendations)

init_db()  # create the log table whether started directly or with "flask run"

if __name__ == "__main__":
    # Debug mode only when asked for: FLASK_DEBUG=1 python3 ai_medicine_bot.py
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1", port=5050)
