from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "votes.json"

# Buat file votes.json jika belum ada
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({"Paslon 1": 0, "Paslon 2": 0, "Paslon 3": 0, "Paslon 4": 0}, f)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/vote', methods=['POST'])
def vote():
    data = request.get_json()
    paslon = data.get("paslon")

    with open(DATA_FILE, "r") as f:
        votes = json.load(f)

    if paslon in votes:
        votes[paslon] += 1

    with open(DATA_FILE, "w") as f:
        json.dump(votes, f)

    return jsonify({"message": "Vote berhasil", "votes": votes})

@app.route('/results', methods=['GET'])
def results():
    with open(DATA_FILE, "r") as f:
        votes = json.load(f)
    return jsonify(votes)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)