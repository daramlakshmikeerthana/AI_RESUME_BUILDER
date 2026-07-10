from flask import Flask, render_template,request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/resume", methods=["POST"])
def resume():
    name = request.form.get("name")
    email = request.form.get("email")
    phone = request.form.get("phone")
    education = request.form.get("education")
    skills = request.form.get("skills")
    projects = request.form.get("projects")
    experience = request.form.get("experience")
    
    return render_template(
        "resume.html",
        name=name,
        email=email,
        phone=phone,
        education=education,
        skills=skills,
        projects=projects,
        experience=experience
    )

if __name__ == "__main__":
    app.run(debug=True)