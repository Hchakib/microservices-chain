from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import time

app = FastAPI()

class Payload(BaseModel):
    message: str
    trace: list = []

@app.post("/api/chain")
async def chain(payload: Payload):
    payload.trace.append({
        "service": "gateway",
        "language": "Python",
        "info": {"received": True},
        "timestamp": time.time()
    })

    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            res = await client.post("http://127.0.0.1:9001/stepA", json=payload.dict())
            return res.json()
        except Exception as e:
            return {"error": "Service A unreachable", "detail": str(e)}

@app.get("/ping")
async def ping():
    return {"ping": "gateway ok"}
