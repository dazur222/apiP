# FastAPI venta receiver

This API accepts `POST` requests at `https://odootest.opik.net/venta` and
prints the raw request body in the API process console. It listens only on
localhost; Caddy handles public HTTPS traffic and proxies requests to it.

## Run on Windows

Open PowerShell in this project folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Keep the API process running. Configure Caddy with the included `Caddyfile`
(or add its site block to your existing Caddy configuration), then reload
Caddy. Caddy must be able to obtain a certificate for `odootest.opik.net`;
the domain's DNS should point to this Windows machine and inbound ports 80
and 443 must reach Caddy.

To check the API locally:

```powershell
Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:8000/venta `
  -ContentType "application/json" `
  -Body '{"order":123,"total":45.67}'
```

The request body appears in the console running Uvicorn. The same request
can be sent publicly to `https://odootest.opik.net/venta` once DNS and Caddy
are configured.
