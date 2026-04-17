from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import httpx
import os

app = FastAPI()

N8N_WEBHOOK_APPEND = os.environ.get("N8N_WEBHOOK_APPEND", "")
N8N_WEBHOOK_UPDATE = os.environ.get("N8N_WEBHOOK_UPDATE", "")
API_KEY = os.environ.get("API_KEY", "")


def check_key(request: Request):
    key = request.headers.get("x-api-key", "")
    if API_KEY and key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")


@app.get("/")
async def health():
    return {"status": "ok", "service": "Assistente Executivo Digital"}


@app.post("/append")
async def append_row(request: Request):
    check_key(request)
    body = await request.json()

    required = ["categoria", "subcategoria", "compromisso", "status"]
    for field in required:
        if field not in body:
            raise HTTPException(status_code=400, detail=f"Campo obrigatório ausente: {field}")

    payload = {
        "categoria":    body["categoria"],
        "subcategoria": body["subcategoria"],
        "compromisso":  body["compromisso"],
        "status":       body.get("status", "Pendente"),
        "observacao":   body.get("observacao", ""),
    }

    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(N8N_WEBHOOK_APPEND, json=payload)

    return JSONResponse(content={"status": "ok", "n8n_status": r.status_code, "payload": payload})


@app.post("/update")
async def update_status(request: Request):
    check_key(request)
    body = await request.json()

    if "match" not in body or "status" not in body:
        raise HTTPException(status_code=400, detail="Campos obrigatórios: match, status")

    payload = {
        "match":        body["match"],
        "status":       body["status"],
        "subcategoria": body.get("subcategoria", ""),
    }

    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(N8N_WEBHOOK_UPDATE, json=payload)

    return JSONResponse(content={"status": "ok", "n8n_status": r.status_code, "payload": payload})


@app.post("/calendar")
async def calendar_event(request: Request):
    check_key(request)
    body = await request.json()
    # Calendar é tratado diretamente pelo Claude via MCP — este endpoint é reserva
    return JSONResponse(content={"status": "ok", "note": "Calendar handled by Claude MCP"})
