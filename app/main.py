from fastapi import FastAPI

# Simple health endpoint kept in `main.py` to avoid import/router issues
app = FastAPI(title="AI Test Engineer", description="API for AI Test Engineer", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "running"}

@app.get("/")
def root():
    return {"message": "Welcome to the AI Test Engineer API", "status": "running"}