from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.language import Language
from app.schemas.language import LanguageCreate, LanguageRead

router = APIRouter(prefix="/languages", tags=["languages"])


@router.get("", response_model=list[LanguageRead])
def list_languages(db: Session = Depends(get_db)):
    return db.scalars(select(Language).where(Language.is_active.is_(True)).order_by(Language.name)).all()


@router.post("", response_model=LanguageRead, status_code=status.HTTP_201_CREATED)
def create_language(payload: LanguageCreate, db: Session = Depends(get_db)):
    language = Language(**payload.model_dump())
    db.add(language)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Cette langue ou ce code existe déjà.")
    db.refresh(language)
    return language
