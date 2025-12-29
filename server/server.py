from flask import Flask, request
import csv
from datetime import datetime
import os

app = Flask(__name__)
FILE = "../data/sensor_data.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", "temperature", "humidity"])

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.json
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now(), data["temperature"], data["humidity"]])
    return "OK"

app.run()

