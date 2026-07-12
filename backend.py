from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def getProfile():
    return {"name": "John Doe", "age": 30, "email": "sivarajc2005@gmail.com"}

def update_profile():
    return "sivaraj"