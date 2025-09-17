from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.innings import InningsCreate, InningsRead
from ..crud.innings import innings_crud

router = APIRouter(prefix="/innings", tags=["Innings"])

@router.post("/", response_model=InningsRead)
def create_innings(innings: InningsCreate, db: Session = Depends(get_db)):
    return innings_crud.create(db=db, obj_in=innings)

@router.get("/{innings_id}", response_model=InningsRead)
def get_innings(innings_id: int, db: Session = Depends(get_db)):
    db_innings = innings_crud.get(db=db, id=innings_id)
    if not db_innings:
        raise HTTPException(status_code=404, detail="Innings not found")
    return db_innings

@router.get("/", response_model=list[InningsRead])
def list_innings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return innings_crud.get_multi(db=db, skip=skip, limit=limit)
