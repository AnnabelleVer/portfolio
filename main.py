import os

from flask import Flask, render_template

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
    about = (
        "I am a junior Python developer and IT STEP Academy student building web applications with Flask, "
        "HTML, CSS, and JavaScript. My background in biophysics helps me approach problems analytically, "
        "while my current focus is backend development, clean user interfaces, and practical portfolio projects."
    )
    tech_stack = [
        "Python",
        "Flask",
        "HTML",
        "CSS",
        "JavaScript",
        "SQL",
        "Git",
        "GitHub",
        "Railway"
    ]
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
            "title": "Personal Interests",
            "desc": [
                "Volleyball enthusiast",
                "55,000 steps in one day",
                "Learning German",
                "Always learning something new"
            ]
        },
        {
            "title": "Science Background",
            "desc": "Background in Biophysics,"
                    "Transitioning from Science to Software Development"
        },
        {
            "title": "Languages",
            "desc": [
                "Russian — Native",
                "English — Intermediate",
                "German — B1"
            ]
        }
    ]
    projects = [
        {
            "title": "MoonBrew Coffee Website",
            "desc": "A coffee shop website concept with a warm visual style, menu sections, and a contact-focused layout.",
            "url": "https://annabellever.github.io/moonbrew-site/"
        },
        {
            "title": "Photographer Portfolio Website",
            "desc": "A portfolio website for presenting photography work with a clean gallery structure and responsive pages.",
            "url": "https://turar-8wkd.vercel.app/"
        },
        {
            "title": "Tihaya Planeta Photography Website",
            "desc": "A second photography-focused website with a quiet visual mood, portfolio presentation, and responsive layout.",
            "url": "https://tihayaplaneta.vercel.app/"
        },
        {
            "title": "Flask Portfolio Website",
            "desc": "This personal portfolio built with Flask, deployed on Railway, and connected to an email contact form."
        },
        {
            "title": "IPTVru",
            "desc": "A web project focused on IPTV content presentation and user-friendly access to media information."
        }
    ]
    return render_template(
        "index.html",
        about=about,
        skills=skills,
        tech_stack=tech_stack,
        projects=projects,
    )

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
