
#dynamic routes and url parameters


from flask import Flask

app=Flask(__name__)

@app.route("/")
def home():
    return " welcome to home page"

@app.route("/users/<name>")
def users(name):
    return f"user name is {name}"

@app.route("/students/<name>/<course>")
def students(name,course):
    return f"welcome to {name} and your{course}"

if __name__=="__main__":
    app.run(debug=True)




