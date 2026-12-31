from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.contribution import Contribution
from app.models.language import Language
from app.schemas.contribution import ContributionCreate, ContributionRead

router = APIRouter(prefix="/contributions", tags=["contributions"])


@router.post("", response_model=ContributionRead, status_code=status.HTTP_201_CREATED)
def create_contribution(payload: ContributionCreate, db: Session = Depends(get_db)):
    if not db.get(Language, payload.language_id):
        raise HTTPException(status_code=404, detail="Langue introuvable.")

    contribution = Contribution(**payload.model_dump(), status="pending", sync_status="synced")
    db.add(contribution)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Cette contribution a déjà été synchronisée.")
    db.refresh(contribution)
    return contribution


@router.get("", response_model=list[ContributionRead])
def list_contributions(db: Session = Depends(get_db)):
    return db.scalars(select(Contribution).order_by(Contribution.created_at.desc())).all()
