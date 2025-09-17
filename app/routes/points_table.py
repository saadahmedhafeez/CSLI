from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.points_table import PointsTableCreate, PointsTableRead
from ..crud.points_table import points_table_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/points-table", tags=["Points Table"])


@router.post("/")
def create_points_entry(entry: PointsTableCreate, db: Session = Depends(get_db)):
    try:
        new_entry = points_table_crud.create(db=db, obj_in=entry)
        return created(new_entry)
    except Exception as e:
        return error_message(str(e))

@router.get("/{entry_id}")
def get_points_entry(entry_id: int, db: Session = Depends(get_db)):
    db_entry = points_table_crud.get(db=db, id=entry_id)
    if not db_entry:
        return not_found("Points entry")
    return success(db_entry)

@router.get("/")
def list_points_table(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    entries = points_table_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(entries)

