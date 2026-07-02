"""Router ROPA — Registo de Atividades de Tratamento (Art. 30 RGPD)."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/ropa", tags=["ROPA (Art. 30)"])


@router.post("/", response_model=schemas.ProcessingActivityOut, status_code=201)
def create_activity(payload: schemas.ProcessingActivityIn, db: Session = Depends(get_db)):
    """Regista uma nova atividade de tratamento."""
    activity = models.ProcessingActivity(**payload.model_dump())
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return activity


@router.get("/", response_model=list[schemas.ProcessingActivityOut])
def list_activities(db: Session = Depends(get_db)):
    """Lista todas as atividades (o inventário RGPD)."""
    return db.query(models.ProcessingActivity).all()


@router.delete("/{activity_id}", status_code=204)
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.get(models.ProcessingActivity, activity_id)
    if not activity:
        raise HTTPException(404, "Atividade não encontrada")
    db.delete(activity)
    db.commit()
