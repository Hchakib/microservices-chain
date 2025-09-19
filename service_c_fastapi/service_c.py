from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI()

class Payload(BaseModel):
    message: str
    trace: list

@app.post("/stepC")
async def step_c(payload: Payload):
    transformed = f"{payload.message} | len={len(payload.message)} | service-c"

    payload.trace.append({
        "service": "service-c",
        "language": "Python",
        "info": {"appended_len": len(payload.message)},
        "timestamp": time.time()
    })

    return {"message": transformed, "trace": payload.trace}

@app.get("/ping")
async def ping():
    return {"ping": "service C ok"}
