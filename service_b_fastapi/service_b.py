from fastapi import FastAPI
from pydantic import BaseModel
import httpx
import time

app = FastAPI()

class Payload(BaseModel):
    message: str
    trace: list

@app.post("/stepB")
async def step_b(payload: Payload):
    # Transformation : inverser le message
    reversed_message = payload.message[::-1]

    # Ajouter une trace
    payload.trace.append({
        "service": "service-b",
        "language": "Python",
        "info": {"reversed": True},
        "timestamp": time.time()
    })

    # Envoyer à Service C
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            res = await client.post(
                "http://127.0.0.1:9003/stepC",
                json={"message": reversed_message, "trace": payload.trace}
            )
            return res.json()
        except Exception as e:
            return {"error": "Service C unreachable", "detail": str(e)}

@app.get("/ping")
async def ping():
    return {"ping": "service B ok"}
