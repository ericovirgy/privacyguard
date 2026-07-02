# Arquitetura do PrivacyGuard

```mermaid
flowchart TB
    U[Utilizador / DPO] -->|HTTP| API[FastAPI app]
    subgraph API[FastAPI]
        R1[/ropa — Art. 30/]
        R2[/dsar — Art. 15-22/]
        R3[/breach — HIBP/]
    end
    R1 & R2 & R3 --> DB[(SQLite<br/>SQLAlchemy)]
    R3 --> H{HIBP_API_KEY?}
    H -->|sim| HIBP[API HIBP real]
    H -->|não| MOCK[Modo mock<br/>determinístico]
```

## Modelo de dados
- **ProcessingActivity** — o inventário RGPD (o que tratamos e porquê).
- **DSAR** — pedidos de titulares, com prazo legal de 30 dias calculado.
- **BreachCheck** — histórico de verificações (evidência de auditoria).
