from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    in_login=True
    marks=74
    return render_template("index.html",in_login=in_login,marks=marks)

if __name__ == "__main__":
    app.run(debug=True)
