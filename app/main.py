from fastapi import FastAPI

app = FastAPI(
    title="Omni Router",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Omni Router :-)"
    }