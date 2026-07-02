"""
database.py — Configuração da base de dados (SQLite via SQLAlchemy 2.0).

SQLite mantém o projeto sem dependências externas (nenhum servidor de BD),
mas o SQLAlchemy permite trocar para PostgreSQL só mudando a DATABASE_URL.
"""
from __future__ import annotations

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./privacyguard.db")

# check_same_thread=False é necessário para SQLite com FastAPI (múltiplas threads)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Base declarativa para todos os modelos ORM."""


def get_db():
    """Dependency do FastAPI: fornece uma sessão e garante o fecho."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Cria as tabelas (idempotente)."""
    # importa os modelos para que sejam registados no metadata
    from app import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
