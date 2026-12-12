from flask import Flask
from uuid import UUID

app=Flask(__name__)

@app.route("/")
def home():
    return " welcome to home page"

@app.route("/users/<int:id>")
def users(id):
    return f"user :{id}"

@app.route("/students/<float:marks>")
def students(marks):
    return f"your {marks} "

@app.route("/customer/<string:name>")
def customer(name):
    return f"your {name} "

@app.route("/files/<path:files_path>")
def files(files_path):
    return f"your {files_path} "

@app.route("/uuid/<uuid:user_id>")
def uuid(user_id):
    return str(user_id)

if __name__=="__main__":
    app.run(debug=True)




