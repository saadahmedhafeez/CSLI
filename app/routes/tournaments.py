from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.tournament import TournamentCreate, TournamentRead
from ..crud.tournament import tournament_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/tournaments", tags=["Tournaments"])


@router.post("/")
def create_tournament(tournament: TournamentCreate, db: Session = Depends(get_db)):
    try:
        new_tournament = tournament_crud.create(db=db, obj_in=tournament)
        return created(new_tournament)
    except Exception as e:
        return error_message(str(e))


@router.get("/{tournament_id}")
def get_tournament(tournament_id: int, db: Session = Depends(get_db)):
    db_tournament = tournament_crud.get(db=db, id=tournament_id)
    if not db_tournament:
        return not_found("Tournament")
    return success(db_tournament)


@router.get("/")
def list_tournaments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    tournaments = tournament_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(tournaments)
