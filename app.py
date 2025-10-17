from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import logging
import os

app = FastAPI()

# --- Logging Setup ---
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

SECRET = os.getenv("SECRET", "12345")

@app.get("/")
async def home():
    return {"status": "running", "message": "FastAPI server is live!"}

@app.get("/task")
async def get_task():
    return {"message": "Use POST method to send task data."}

@app.post("/task")
async def receive_task(request: Request):
    try:
        data = await request.json()
        email = data.get("email")
        secret = data.get("secret")
        task = data.get("task")
        round_ = data.get("round")
        nonce = data.get("nonce")
        brief = data.get("brief")

        if secret != SECRET:
            logging.warning(f"Invalid secret: {secret}")
            return JSONResponse(status_code=403, content={"error": "Forbidden"})

        logging.info(f"Received: {data}")
        return {
            "status": "received",
            "email": email,
            "task": task,
            "round": round_,
            "nonce": nonce,
            "brief": brief
        }

    except Exception as e:
        logging.error(f"Error: {e}")
        return JSONResponse(status_code=400, content={"error": str(e)})

@app.post("/ping")
async def ping():
    return {"ping": "pong"}