from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.innings import InningsCreate
from ..crud.innings import innings_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/innings", tags=["Innings"])

@router.post("/")
def create_innings(innings: InningsCreate, db: Session = Depends(get_db)):
    try:
        new_innings = innings_crud.create(db=db, obj_in=innings)
        return created(new_innings)
    except Exception as e:
        return error_message(str(e))

@router.get("/{innings_id}")
def get_innings(innings_id: int, db: Session = Depends(get_db)):
    db_innings = innings_crud.get(db=db, id=innings_id)
    if not db_innings:
        return not_found("Innings")
    return success(db_innings)

@router.get("/")
def list_innings(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    innings_list = innings_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(innings_list)
