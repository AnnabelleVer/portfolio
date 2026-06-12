import os
import urllib.parse
import urllib.request

from flask import Flask, flash, redirect, render_template, request, url_for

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


def send_contact_message(name, sender_email, message_text):
    access_key = os.environ.get("WEB3FORMS_ACCESS_KEY", "")
    if not access_key:
        raise RuntimeError("WEB3FORMS_ACCESS_KEY is not configured")

    data = urllib.parse.urlencode(
        {
            "access_key": access_key,
            "subject": "Новое сообщение с сайта-визитки",
            "from_name": "Portfolio contact form",
            "name": name,
            "email": sender_email,
            "message": message_text,
        }
    ).encode("utf-8")

    request_data = urllib.request.Request(
        "https://api.web3forms.com/submit",
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with urllib.request.urlopen(request_data, timeout=15) as response:
        result = response.read().decode("utf-8")

    if '"success":true' not in result.replace(" ", "").lower():
        raise RuntimeError(f"Web3Forms rejected the message: {result}")


@app.route('/')
def home():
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
    )


@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    message = request.form.get('message', '').strip()

    try:
        send_contact_message(name, email, message)
        flash(f"Спасибо, {name}! Сообщение отправлено.")
    except Exception:
        app.logger.exception("Could not send contact form message")
        flash("Не получилось отправить сообщение. Попробуйте позже.")

    return redirect(url_for("home"))

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
