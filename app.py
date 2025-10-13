from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Existing model for /echo
class Message(BaseModel):
    text: str

# New model for project tasks
class TaskRequest(BaseModel):
    email: str
    secret: str
    task: str
    round: int
    nonce: str
    brief: str

# GET endpoint - home page
@app.get("/")
def home():
    return {"message": "🚀 FastAPI app is running successfully!"}

# POST endpoint - echo
@app.post("/echo")
def echo(msg: Message):
    return {"you_sent": msg.text}

# POST endpoint - handle task requests
@app.post("/task")
def handle_task(request: TaskRequest):
    """
    For now, this just echoes back some fields to confirm receipt.
    Later, you can add logic to process tasks like "build" and "revise".
    """
    # Example: print to console (useful for debugging on Render)
    print(f"Received task: {request.task} from {request.email}, round {request.round}")

    # Respond with basic info
    return {
        "status": "received",
        "email": request.email,
        "task": request.task,
        "round": request.round,
        "nonce": request.nonce,
        "brief": request.brief
    }
