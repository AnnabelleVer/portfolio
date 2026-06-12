import os

from flask import Flask, flash, render_template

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
        web3forms_access_key=os.environ.get("WEB3FORMS_ACCESS_KEY", ""),
    )

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
