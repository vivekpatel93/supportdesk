from fastapi import FastAPI

app = FastAPI(title="Support Desk")

@app.get("/health")
def health():
    return {"status":"ok"}