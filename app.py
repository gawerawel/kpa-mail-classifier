from flask import Flask, render_template, request, jsonify
import joblib
from model.spoof_detector import is_fake_kpa

app = Flask(__name__)

emails = [
    {
        "from": "hr@kpa.com",
        "to": "employee@kpa.com",
        "subject": "Team Meeting Reminder",
        "body": "Hello Team,\n\nThis is a reminder that the weekly project meeting has been moved to tomorrow at 10:00 AM.\n\nRegards,\nHR Department",
        "malicious": False
    },
    {
        "from": "security@kpaa.com",
        "to": "employee@kpa.com",
        "subject": "URGENT Verify Account",
        "body": "Your KPA account has been suspended.\n\nClick immediately and confirm your password to restore access.",
        "malicious": True
    },
    {
        "from": "admin@kpa.com",
        "to": "employee@kpa.com",
        "subject": "Office Access Update",
        "body": "Staff access cards will be updated next week.\n\nPlease visit reception to confirm your details.",
        "malicious": False
    }
]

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