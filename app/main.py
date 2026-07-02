"""
main.py — Aplicação FastAPI do PrivacyGuard.

Junta os routers (ROPA, DSAR, Breach), cria as tabelas no arranque (via
lifespan — a forma atual recomendada, o on_event está deprecated) e serve
um dashboard mínimo em "/". Documentação interativa em /docs (Swagger).
"""
from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.database import init_db
from app.routers import breach, dsar, ropa


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ciclo de vida da app: cria tabelas no arranque."""
    init_db()
    yield
    # (sem cleanup necessário para SQLite local)


app = FastAPI(
    title="PrivacyGuard",
    description="Toolkit de proteção de dados (RGPD): ROPA, DSAR e breach monitoring.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(ropa.router)
app.include_router(dsar.router)
app.include_router(breach.router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def dashboard():
    """Dashboard mínimo com links para as áreas principais."""
    return """
    <!DOCTYPE html><html lang="pt"><head><meta charset="utf-8">
    <title>PrivacyGuard</title>
    <style>
      body{font-family:system-ui,sans-serif;background:#0f172a;color:#e2e8f0;
           max-width:720px;margin:3rem auto;padding:0 1rem;line-height:1.6}
      a{color:#38bdf8} .card{background:#1e293b;padding:1rem 1.25rem;border-radius:12px;margin:.75rem 0}
      code{background:#0f172a;padding:.1rem .4rem;border-radius:6px}
    </style></head><body>
      <h1>🔐 PrivacyGuard</h1>
      <p>Toolkit de proteção de dados alinhado com o RGPD.</p>
      <div class="card"><strong>📋 ROPA</strong> — Registo de Atividades de Tratamento (Art. 30)<br>
        <code>GET /ropa</code></div>
      <div class="card"><strong>📨 DSAR</strong> — Pedidos de titulares com prazo de 30 dias<br>
        <code>POST /dsar</code></div>
      <div class="card"><strong>🕵️ Breach</strong> — Verificação de fugas de dados (HIBP)<br>
        <code>POST /breach/check</code></div>
      <p>👉 API interativa em <a href="/docs">/docs</a></p>
    </body></html>
    """
