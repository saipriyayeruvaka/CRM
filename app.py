from flask import Flask, request, jsonify
import mysql.connector
from datetime import datetime

from scorer import calculate_score
from explain import explain
from recommend import recommend

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="saipriya",
    database="crm"
)

cursor = db.cursor(dictionary=True)


@app.route("/score", methods=["POST"])
def score():

    lead = request.json

    lead["enquiry_date"] = datetime.strptime(
        lead["enquiry_date"], "%Y-%m-%d"
    ).date()

    score = calculate_score(lead)
    reason = explain(lead)
    action = recommend(score)

    return jsonify({
        "score": score,
        "reason": reason,
        "action": action
    })


if __name__ == "__main__":
    app.run(port=5001)