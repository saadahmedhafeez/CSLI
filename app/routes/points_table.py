from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.points_table import PointsTableCreate, PointsTableRead
from ..crud.points_table import points_table_crud

router = APIRouter(prefix="/points-table", tags=["Points Table"])

@router.post("/", response_model=PointsTableRead)
def create_points_entry(entry: PointsTableCreate, db: Session = Depends(get_db)):
    return points_table_crud.create(db=db, obj_in=entry)

@router.get("/{entry_id}", response_model=PointsTableRead)
def get_points_entry(entry_id: int, db: Session = Depends(get_db)):
    db_entry = points_table_crud.get(db=db, id=entry_id)
    if not db_entry:
        raise HTTPException(status_code=404, detail="Points entry not found")
    return db_entry

@router.get("/", response_model=list[PointsTableRead])
def list_points_table(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return points_table_crud.get_multi(db=db, skip=skip, limit=limit)
