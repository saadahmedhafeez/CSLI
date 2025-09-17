from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.match import MatchCreate, MatchRead
from ..crud.match import match_crud

router = APIRouter(prefix="/matches", tags=["Matches"])

@router.post("/", response_model=MatchRead)
def create_match(match: MatchCreate, db: Session = Depends(get_db)):
    return match_crud.create(db=db, obj_in=match)

@router.get("/{match_id}", response_model=MatchRead)
def get_match(match_id: int, db: Session = Depends(get_db)):
    db_match = match_crud.get(db=db, id=match_id)
    if not db_match:
        raise HTTPException(status_code=404, detail="Match not found")
    return db_match

@router.get("/", response_model=list[MatchRead])
def list_matches(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return match_crud.get_multi(db=db, skip=skip, limit=limit)
