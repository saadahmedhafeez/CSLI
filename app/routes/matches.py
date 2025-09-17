from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.match import MatchCreate
from ..crud.match import match_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/matches", tags=["Matches"])

@router.post("/")
def create_match(match: MatchCreate, db: Session = Depends(get_db)):
    try:
        new_match = match_crud.create(db=db, obj_in=match)
        return created(new_match)
    except Exception as e:
        return error_message(str(e))


@router.get("/{match_id}")
def get_match(match_id: int, db: Session = Depends(get_db)):
    db_match = match_crud.get(db=db, id=match_id)
    if not db_match:
        return not_found("Match")
    return success(db_match)


@router.get("/")
def list_matches(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    matches = match_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(matches)
