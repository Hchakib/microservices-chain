import httpx

payload = {"message": "Bonjour microservices", "trace": []}

res = httpx.post("http://127.0.0.1:8000/api/chain", json=payload)
print("Response:", res.json())
