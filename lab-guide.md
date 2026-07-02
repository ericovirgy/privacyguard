# 🧪 Lab Guide — PrivacyGuard

## Módulo 0 — Arranque (10 min)
```bash
docker compose up --build      # ou uvicorn app.main:app --reload
```
Abre `/docs` e explora os endpoints no Swagger.

## Módulo 1 — RGPD na prática (25 min)
- **Conceito:** o Art. 30 obriga a manter um registo de atividades de tratamento.
  Pensa nele como o "inventário de dados" — não podes proteger o que não conheces.
- **Exercício:** cria 3 atividades reais do teu contexto (ex: newsletter, inscrições).
- **Pergunta:** que base legal (Art. 6) se aplica a cada uma?

## Módulo 2 — DSAR e prazos (25 min)
- **Conceito:** o titular tem direitos (acesso, apagamento...). A resposta tem
  prazo legal de **30 dias**. O `due_at` e `days_remaining` modelam esse SLA.
- **Exercício:** cria um pedido de "erasure" e atualiza o estado até "completed".
- **Desafio:** adiciona um endpoint que liste apenas os pedidos com < 7 dias
  restantes (alerta de prazo).

## Módulo 3 — Breach monitoring (20 min)
- **Conceito:** HIBP agrega fugas de dados públicas. Verificar contas é parte de
  higiene de segurança e de resposta a incidentes.
- **Exercício:** corre o check em modo mock; depois lê `app/services/hibp.py`
  e percebe como o fallback gracioso evita que a app rebente sem chave.
- **Pergunta:** porque persistimos o histórico de checks? (pista: auditoria)

## Módulo 4 — Endurecimento (opcional, 40 min)
- [ ] Adicionar autenticação (API key ou OAuth2).
- [ ] Migrar SQLite → PostgreSQL (só muda a `DATABASE_URL`).
- [ ] Cifrar `subject_email` em repouso.

## Ligação ao bootcamp
Consolida: criptografia/privacidade, Python, APIs, e a componente de
governança de dados — o núcleo de uma função de Data Protection / GRC.
