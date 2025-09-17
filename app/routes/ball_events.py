from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.ball_event import BallEventCreate
from ..crud.ball_event import ball_event_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/ball-events", tags=["Ball Events"])


@router.post("/")
def create_ball_event(event: BallEventCreate, db: Session = Depends(get_db)):
    try:
        new_event = ball_event_crud.create(db=db, obj_in=event)
        return created(new_event)
    except Exception as e:
        return error_message(str(e))


@router.get("/{event_id}")
def get_ball_event(event_id: int, db: Session = Depends(get_db)):
    db_event = ball_event_crud.get(db=db, id=event_id)
    if not db_event:
        return not_found("Ball Event")
    return success(db_event)


@router.get("/")
def list_ball_events(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    events = ball_event_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(events)
