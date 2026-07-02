"""
schemas.py — Modelos Pydantic para validação de entrada/saída da API.

Separar os schemas (API) dos models (BD) é boa prática: a fronteira da API
não expõe diretamente a estrutura da base de dados.
"""
from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr


# ---- ROPA (Art. 30) ----
class ProcessingActivityIn(BaseModel):
    name: str
    purpose: str
    legal_basis: str          # ex: "consentimento", "contrato", "interesse legítimo"
    data_categories: str
    retention: str
    controller: str = ""


class ProcessingActivityOut(ProcessingActivityIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime


# ---- DSAR ----
DSARType = Literal["access", "erasure", "rectification", "portability", "objection"]


class DSARIn(BaseModel):
    subject_email: EmailStr
    request_type: DSARType
    notes: str = ""


class DSAROut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    subject_email: str
    request_type: str
    status: str
    notes: str
    created_at: datetime
    due_at: datetime
    days_remaining: int = 0    # calculado no router


class DSARStatusUpdate(BaseModel):
    status: Literal["received", "in_progress", "completed", "rejected"]


# ---- Breach ----
class BreachIn(BaseModel):
    account: str               # email ou username a verificar


class BreachOut(BaseModel):
    account: str
    breaches_found: int
    breaches: list[str]
    source: str                # "hibp" ou "mock"
