from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AgentRegistration(BaseModel):
    did: str
    url: str
    service: str

REGISTRY = dict()

@app.post("/register")
async def register_agent(register: AgentRegistration):
    REGISTRY.update(
        {f"did:anp:{register.did}": {
            "url": register.url,
            "service": register.service}
        })

    return {
        "status": "success",
        "message": "Registered successfully"
    }

@app.get("/search")
async def search_agent(service: str):
    for did, info in REGISTRY.items():
        if info.get("service") == service:
            return {
                "did": did,
                "url": info.get("url"),
                "service": info.get("service")
            }
    return {"error": "Niemand gefunden"}