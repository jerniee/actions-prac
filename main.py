from fastapi import FastAPI

APP_VERSION = "1.0.0"
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from FastAPI!"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/info")
def info():
    return {"app": "actions-test", "version": APP_VERSION, "port": 8000}
