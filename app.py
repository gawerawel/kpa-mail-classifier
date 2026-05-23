from flask import Flask, render_template, request, jsonify
import joblib
from model.spoof_detector import is_fake_kpa

app = Flask(__name__)

emails = []

model = joblib.load("email_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send_email():
    data = request.json

    sender = data["from"]
    receiver = data["to"]
    subject = data["subject"]
    body = data["body"]

    combined_text = f"{subject} {body}"

    prediction = model.predict([combined_text])[0]

    malicious = prediction == "malicious" or is_fake_kpa(sender)

    email = {
        "from": sender,
        "to": receiver,
        "subject": subject,
        "body": body,
        "malicious": malicious
    }

    emails.insert(0, email)

    return jsonify({"success": True})

@app.route("/emails")
def get_emails():
    return jsonify(emails)

if __name__ == "__main__":
    app.run(debug=True)