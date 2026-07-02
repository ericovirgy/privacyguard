"""Router Breach — verifica fugas de dados via HIBP (real ou mock)."""
from __future__ import annotations

import json

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.services import hibp

router = APIRouter(prefix="/breach", tags=["Breach Monitoring"])


@router.post("/check", response_model=schemas.BreachOut)
def check(payload: schemas.BreachIn, db: Session = Depends(get_db)):
    """Verifica se uma conta aparece em fugas conhecidas e regista o resultado."""
    breaches, source = hibp.check_account(payload.account)

    # persistir para histórico/auditoria
    record = models.BreachCheck(
        account=payload.account,
        breaches_found=len(breaches),
        detail=json.dumps(breaches, ensure_ascii=False),
    )
    db.add(record)
    db.commit()

    return schemas.BreachOut(
        account=payload.account,
        breaches_found=len(breaches),
        breaches=breaches,
        source=source,
    )


@router.get("/history")
def history(db: Session = Depends(get_db)):
    """Histórico de verificações (evidência para auditoria)."""
    rows = db.query(models.BreachCheck).order_by(models.BreachCheck.checked_at.desc()).all()
    return [
        {"account": r.account, "breaches_found": r.breaches_found,
         "breaches": json.loads(r.detail or "[]"), "checked_at": r.checked_at}
        for r in rows
    ]
