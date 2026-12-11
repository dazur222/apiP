from fastapi import FastAPI, Request

app = FastAPI()


@app.post("/venta")
async def receive_venta(request: Request) -> dict[str, str]:
    body = (await request.body()).decode("utf-8", errors="replace")
    print(f"POST /venta (content-type: {request.headers.get('content-type', 'unknown')})")
    print(body, flush=True)
    return {"status": "received"}
