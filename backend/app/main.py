from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {
        "status": "on",
        "message": "Welcome to JobPilot Application"
    }

@app.get("/health")
async def get_health():
    return {
        "message": "Application is healthy"
    }