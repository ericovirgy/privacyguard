"""Router DSAR — pedidos de titulares de dados, com prazo legal de 30 dias."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/dsar", tags=["DSAR (Art. 15-22)"])

RGPD_DEADLINE_DAYS = 30


def _with_days_remaining(req: models.DSAR) -> schemas.DSAROut:
    """Anexa os dias restantes até ao prazo legal."""
    out = schemas.DSAROut.model_validate(req)
    due = req.due_at
    if due.tzinfo is None:
        due = due.replace(tzinfo=timezone.utc)
    out.days_remaining = (due - datetime.now(timezone.utc)).days
    return out


@router.post("/", response_model=schemas.DSAROut, status_code=201)
def create_dsar(payload: schemas.DSARIn, db: Session = Depends(get_db)):
    """Regista um pedido e calcula automaticamente o prazo de 30 dias."""
    req = models.DSAR(
        subject_email=payload.subject_email,
        request_type=payload.request_type,
        notes=payload.notes,
        due_at=datetime.now(timezone.utc) + timedelta(days=RGPD_DEADLINE_DAYS),
    )
    db.add(req)
    db.commit()
    db.refresh(req)
    return _with_days_remaining(req)


@router.get("/", response_model=list[schemas.DSAROut])
def list_dsar(db: Session = Depends(get_db)):
    return [_with_days_remaining(r) for r in db.query(models.DSAR).all()]


@router.patch("/{dsar_id}", response_model=schemas.DSAROut)
def update_status(dsar_id: int, payload: schemas.DSARStatusUpdate, db: Session = Depends(get_db)):
    req = db.get(models.DSAR, dsar_id)
    if not req:
        raise HTTPException(404, "Pedido não encontrado")
    req.status = payload.status
    db.commit()
    db.refresh(req)
    return _with_days_remaining(req)
