# Imagem enxuta — Python 3.12 slim
FROM python:3.12-slim

WORKDIR /app

# instalar dependências primeiro (melhor cache de layers)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copiar código
COPY app ./app

EXPOSE 8000

# uvicorn em produção-lite (1 worker; escala com --workers atrás de um proxy)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
