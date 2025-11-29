from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="SyMoNeuRaL Minimal API",
    description="A minimal FastAPI backend for testing the SyMoNeuRaL stack.",
    version="1.0.0"
)

class Message(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "SyMoNeuRaL API is running!"}

@app.post("/echo")
async def echo_message(msg: Message):
    return {"you_sent": msg.text}
