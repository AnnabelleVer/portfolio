import os
import smtplib
from email.message import EmailMessage

from flask import Flask, flash, render_template, request

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "super_secret_key")


def load_env_file():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if not os.path.exists(env_path):
        return

    with open(env_path, encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file()


def send_contact_email(name, sender_email, message_text):
    smtp_host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    smtp_username = os.environ.get("SMTP_USERNAME")
    smtp_password = os.environ.get("SMTP_PASSWORD", "").replace(" ", "")
    contact_email = os.environ.get("CONTACT_EMAIL", smtp_username)

    if not all([smtp_host, smtp_port, smtp_username, smtp_password, contact_email]):
        raise RuntimeError("Email settings are not configured")

    message = EmailMessage()
    message["Subject"] = f"New message from portfolio: {name}"
    message["From"] = smtp_username
    message["To"] = contact_email
    message["Reply-To"] = sender_email
    message.set_content(
        f"Name: {name}\n"
        f"Email: {sender_email}\n\n"
        f"Message:\n{message_text}"
    )

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.send_message(message)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()

        try:
            send_contact_email(name, email, message)
            flash(f"Спасибо, {name}! Сообщение отправлено.")
        except smtplib.SMTPAuthenticationError:
            app.logger.exception("Gmail rejected SMTP credentials")
            flash("Gmail не принял пароль приложения. Проверьте SMTP_PASSWORD в настройках.")
        except Exception:
            app.logger.exception("Could not send contact form email")
            flash("Не получилось отправить сообщение. Проверьте настройки почты.")

    skills = [
        {
            "title": "Python & Backend Development",
            "desc": "Python, Flask, SQL, API Development"
        },
        {
            "title": "Frontend Development",
            "desc": "HTML, CSS, JavaScript, React, Responsive Web Design"
        },
        {
            "title": "IT Education & Projects",
            "desc": "IT STEP Academy Student, Web Applications, Portfolio Projects"
        },
        {
            "title": "Fun Facts",
            "desc": [
                "🏐 Volleyball enthusiast",
                "🚶 55,000 steps in one day",
                "🇩🇪 Learning German",
                "☕ Powered by coffee",
                "💡 Always learning something new"
            ]
        },
        {
            "title": "Science Background",
            "desc": "Background in Biophysics,"
                    "Transitioning from Science to Software Development"
        },
        {
            "title": "Languages",
            "desc": "Russian, English and German"
        }
    ]
    return render_template(
        "index.html",
        skills=skills,
        web3forms_access_key=os.environ.get("WEB3FORMS_ACCESS_KEY", ""),
    )

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
