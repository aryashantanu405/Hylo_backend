from fastapi import FastAPI

app = FastAPI(title="Hylo API")

@app.get("/")
def read_root():
    return {"message": "Welcome to Hylo API"}
