from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Message(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "🚀 FastAPI app is running successfully!"}

@app.post("/echo")
def echo(msg: Message):
    return {"you_sent": msg.text}
