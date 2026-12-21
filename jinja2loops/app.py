
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    courses = ["python", "cpp", "java", "fastapi"]

    students = {
        "name": "vishal",
        "course": "btech",
        "age": 21
    }

    return render_template(
        "index.html",
        courses=courses,
        students=students
    )

if __name__ == "__main__":
    app.run(debug=True)
