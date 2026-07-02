# 🔐 PrivacyGuard

> Toolkit de proteção de dados alinhado com o **RGPD**: Registo de Atividades de Tratamento (ROPA), gestão de pedidos de titulares (DSAR) e monitorização de fugas de dados.

![Python](https://img.shields.io/badge/python-3.12+-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688) ![Tests](https://img.shields.io/badge/tests-passing-brightgreen) ![License](https://img.shields.io/badge/license-MIT-green)

## 🎯 Objetivo

Dar a uma PME ou associação as três funções operacionais mais pedidas em conformidade RGPD, numa API leve e auto-hospedável:

1. 📋 **ROPA (Art. 30)** — inventário do que se faz com dados pessoais.
2. 📨 **DSAR (Art. 15-22)** — registo de pedidos com o prazo legal de **30 dias** calculado automaticamente.
3. 🕵️ **Breach monitoring** — verificação de contas contra fugas conhecidas (HIBP), com **modo mock** para funcionar sem chave.

## 💡 Why this project?

A minha experiência de proteção de dados vem da função no CPV e do trabalho institucional no escutismo, onde geri dados de milhares de pessoas. No bootcamp da Ironhack toquei em criptografia e privacidade; aqui juntei as duas coisas numa ferramenta que resolve tarefas reais de um DPO. É deliberadamente **privacy-first e self-hosted** — os dados nunca saem da infraestrutura de quem a corre.

## 📋 Pré-requisitos

- Python 3.12+ **ou** Docker + Docker Compose
- (Opcional) Chave da API HIBP para verificações reais

## 🚀 Instalação e execução

### Opção A — Docker (recomendado)
```bash
docker compose up --build
# API em http://127.0.0.1:8000  ·  Swagger em http://127.0.0.1:8000/docs
```

### Opção B — Local
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 🧪 Testes
```bash
pytest -v
```

## 📡 Exemplos de uso (API)

```bash
# Registar uma atividade de tratamento
curl -X POST http://127.0.0.1:8000/ropa/ -H "Content-Type: application/json" -d '{
  "name": "Lista de contactos de voluntários",
  "purpose": "Coordenação de atividades",
  "legal_basis": "interesse legítimo",
  "data_categories": "nome, email, telefone",
  "retention": "2 anos após fim da colaboração"
}'

# Registar um pedido de acesso (DSAR) — prazo de 30 dias calculado
curl -X POST http://127.0.0.1:8000/dsar/ -H "Content-Type: application/json" -d '{
  "subject_email": "titular@example.com", "request_type": "access"
}'

# Verificar fuga de dados (mock se não houver HIBP_API_KEY)
curl -X POST http://127.0.0.1:8000/breach/check -H "Content-Type: application/json" -d '{
  "account": "user@example.com"
}'
```

## 🖼️ Screenshots esperados
- Dashboard em `/` com as três áreas
- Swagger UI interativo em `/docs`
- Resposta de DSAR mostrando `days_remaining`

## ⚠️ Notas & Ética
- Ferramenta **educativa**; não é aconselhamento jurídico nem substitui um DPO.
- Em produção: adicionar autenticação, cifra em repouso e migrar SQLite → PostgreSQL.
- O modo mock do HIBP é determinístico e não faz chamadas de rede.

## 🧠 Autoaprendizagem
Ver [`lab-guide.md`](lab-guide.md) e a arquitetura em [`docs/diagrams/architecture.md`](docs/diagrams/architecture.md).

## 📜 Licença
MIT — ver [LICENSE](LICENSE).
