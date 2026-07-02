"""
models.py — Modelos ORM alinhados com o RGPD.

- ProcessingActivity: Registo de Atividades de Tratamento (Art. 30 RGPD / ROPA).
- DSAR: Pedidos de Titulares de Dados (Art. 15-22 — acesso, apagamento, etc.).
- BreachCheck: histórico de verificações de fugas de dados (HIBP).
"""
from __future__ import annotations

from datetime import datetime, timezone

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def _now() -> datetime:
    return datetime.now(timezone.utc)


class ProcessingActivity(Base):
    """Art. 30 RGPD — o inventário de "o que fazemos com dados pessoais"."""
    __tablename__ = "processing_activities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    purpose: Mapped[str] = mapped_column(Text)                 # finalidade
    legal_basis: Mapped[str] = mapped_column(String(100))      # base legal (Art. 6)
    data_categories: Mapped[str] = mapped_column(Text)         # categorias de dados
    retention: Mapped[str] = mapped_column(String(200))        # prazo de conservação
    controller: Mapped[str] = mapped_column(String(200), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=_now)


class DSAR(Base):
    """Pedido de titular de dados (Data Subject Access Request)."""
    __tablename__ = "dsar_requests"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    subject_email: Mapped[str] = mapped_column(String(200))
    request_type: Mapped[str] = mapped_column(String(50))      # access/erasure/rectification/portability
    status: Mapped[str] = mapped_column(String(30), default="received")  # received/in_progress/completed/rejected
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=_now)
    # Prazo legal RGPD: 30 dias. O router calcula os dias restantes.
    due_at: Mapped[datetime] = mapped_column(DateTime)


class BreachCheck(Base):
    """Resultado de uma verificação de fuga de dados."""
    __tablename__ = "breach_checks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    account: Mapped[str] = mapped_column(String(200))
    breaches_found: Mapped[int] = mapped_column(Integer, default=0)
    detail: Mapped[str] = mapped_column(Text, default="")      # JSON com nomes das breaches
    checked_at: Mapped[datetime] = mapped_column(DateTime, default=_now)
