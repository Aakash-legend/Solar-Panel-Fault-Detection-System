from flask import Flask, render_template, request
from ultralytics import YOLO
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure the upload directory exists so file.save doesn't throw FileNotFoundError
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

try:
    model = YOLO("runs/classify/train/weights/best.pt")
except Exception as e:
    print("Warning: Custom weights not found. Falling back to base model.")
    model = YOLO("yolov8n-cls.pt")


def get_severity(predicted_class):
    severity_map = {
        "Clean": "No Fault",
        "Dusty": "Low",
        "Bird-drop": "Moderate",
        "Snow-Covered": "Moderate",
        "Electrical-damage": "High",
        "Physical-Damage": "Critical"
    }
    return severity_map.get(predicted_class, "Unknown")


def get_maintenance(predicted_class):
    maintenance_map = {
        "Clean": "No action required",
        "Dusty": "Clean panel surface",
        "Bird-drop": "Remove debris manually",
        "Snow-Covered": "Clear snow immediately",
        "Electrical-damage": "Inspect wiring and diode connections",
        "Physical-Damage": "Replace or repair panel"
    }
    return maintenance_map.get(predicted_class, "Check manually")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]

    if file.filename == "":
        return "No selected file"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    results = model.predict(source=filepath)

    # Initialize variables to avoid UnboundLocalError
    predicted_class = "Unknown"
    confidence = 0.0

    if results:
        for result in results:
            predicted_class = result.names[result.probs.top1]
            confidence = float(result.probs.top1conf)

    severity = get_severity(predicted_class)
    maintenance = get_maintenance(predicted_class)

    return render_template(
        "result.html",
        image=filepath,
        prediction=predicted_class,
        confidence=round(confidence * 100, 2),
        severity=severity,
        maintenance=maintenance
    )
def estimate_power_loss(predicted_class):
    loss_map = {
        "Clean": 0,
        "Dusty": 8,
        "Bird-drop": 12,
        "Snow-Covered": 18,
        "Electrical-damage": 30,
        "Physical-Damage": 40
    }
    return loss_map.get(predicted_class, 0)


def get_priority(severity):
    priority_map = {
        "No Fault": "None",
        "Low": "Low",
        "Moderate": "Medium",
        "High": "High",
        "Critical": "Immediate"
    }
    return priority_map.get(severity)

if __name__ == "__main__":
    app.run(debug=True)