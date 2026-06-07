import httpx
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict, Any
import logging
from contextlib import asynccontextmanager

LAGER = {
    "milch": {"bestand": 10, "preis": 1.49},
    "brot": {"bestand": 5, "preis": 2.49},
    "kaese": {"bestand": 0, "preis": 3.19}
}

class JSONRPCRequest(BaseModel):
    jsonrpc: str
    method: str
    params: Dict[str, Any]
    id: int

@asynccontextmanager
async def lifespan(app: FastAPI):
    logging.info("Server starting...")

    DIRECTORY_URL = "http://localhost:8000/register"
    payload = {
        "did": "verkauefer-bochum",
        "url": "http://localhost:9000/a2a/message",
        "service": "lebensmittel"
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(DIRECTORY_URL, json=payload)
            logging.info(f"Registration successful: {response.json()}")
        except Exception as e:
            logging.error(f"Directory node not callable: {e}")
    yield

    logging.info("Server stopping...")

app = FastAPI(lifespan=lifespan)

@app.post("/a2a/message")
async def handle_a2a_message(request: JSONRPCRequest):
    response_bad = {
        "jsonrpc": "2.0",
        "error": {
            "code": -32000,
            "message": "Artikel nicht im Bestand"
        },
        "id": request.id
    }

    logging.info(f"Befehl erhalten: {request.method}")

    article = request.params.get("item").lower()
    quantity = request.params.get("quantity")
    if request.method == "check_availability":
       if article in LAGER:
            if quantity <= LAGER.get(article).get("bestand"):
                preis = quantity * LAGER.get(article).get("preis")
                return {"jsonrpc": "2.0","result": {"verfuegbar": True,"gesamtpreis": preis},"id": request.id}
            else:
                return response_bad
       else:
           return response_bad

    elif request.method == "buy_article":
        if article in LAGER:
            bestand = LAGER.get(article).get("bestand")
            if quantity <= LAGER.get(article).get("bestand"):
                preis = quantity * LAGER.get(article).get("preis")
                LAGER[article].update({"bestand": bestand - quantity})
                return {"jsonrpc": "2.0", "result": {"verfuegbar": True, "gesamtpreis": preis}, "id": request.id}
            else:
                return response_bad
        else:
            return response_bad