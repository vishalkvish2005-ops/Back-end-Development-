from flask import Flask,request

app=Flask(__name__)

@app.route("/search")
def search():
    name=request.args.get("name","geust")
    course=request.args.get("course","unknow")
        

    return f"{name} is study {course}"

if __name__=="__main__":
    app.run(debug=True)

