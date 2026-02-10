from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Server is running!", "message": "Hello from your mobile backend"}