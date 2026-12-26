from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home ():
    return {"home":"welcome to home page"}

@app.get("/about")
def about():
    return {"about":"welcome to about page"}

@app.get("/contact")
def contact():
    return {"contact":"welcome to contact page"}