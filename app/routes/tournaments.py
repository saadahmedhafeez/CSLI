from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.tournament import TournamentCreate, TournamentRead
from ..crud.tournament import tournament_crud

router = APIRouter(prefix="/tournaments", tags=["Tournaments"])

@router.post("/", response_model=TournamentRead)
def create_tournament(tournament: TournamentCreate, db: Session = Depends(get_db)):
    return tournament_crud.create(db=db, obj_in=tournament)

@router.get("/{tournament_id}", response_model=TournamentRead)
def get_tournament(tournament_id: int, db: Session = Depends(get_db)):
    db_tournament = tournament_crud.get(db=db, id=tournament_id)
    if not db_tournament:
        raise HTTPException(status_code=404, detail="Tournament not found")
    return db_tournament

@router.get("/", response_model=list[TournamentRead])
def list_tournaments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return tournament_crud.get_multi(db=db, skip=skip, limit=limit)
