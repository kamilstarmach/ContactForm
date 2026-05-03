from flask import Flask, render_template, request, redirect, flash
import smtplib
import os
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "supersecretkey"

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/send", methods=["POST"])
def send():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    if not name or not email or not message:
        flash("All fields are required!")
        return redirect("/")

    msg = MIMEText(f"From: {name}\nEmail: {email}\n\n{message}")
    msg["Subject"] = "New Contact Form Message"
    msg["From"] = EMAIL
    msg["To"] = EMAIL

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(EMAIL, PASSWORD)
            connection.send_message(msg)

        flash("Message sent successfully!")
    except Exception as e:
        flash("Something went wrong. Try again later.")

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)