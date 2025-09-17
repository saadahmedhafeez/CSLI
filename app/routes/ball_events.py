from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.ball_event import BallEventCreate, BallEventRead
from ..crud.ball_event import ball_event_crud

router = APIRouter(prefix="/ball-events", tags=["Ball Events"])

@router.post("/", response_model=BallEventRead)
def create_ball_event(event: BallEventCreate, db: Session = Depends(get_db)):
    return ball_event_crud.create(db=db, obj_in=event)

@router.get("/{event_id}", response_model=BallEventRead)
def get_ball_event(event_id: int, db: Session = Depends(get_db)):
    db_event = ball_event_crud.get(db=db, id=event_id)
    if not db_event:
        raise HTTPException(status_code=404, detail="Ball event not found")
    return db_event

@router.get("/", response_model=list[BallEventRead])
def list_ball_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return ball_event_crud.get_multi(db=db, skip=skip, limit=limit)
