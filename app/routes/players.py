from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.player import PlayerCreate, PlayerRead
from ..crud.player import player_crud

router = APIRouter(prefix="/players", tags=["Players"])

@router.post("/", response_model=PlayerRead)
def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    return player_crud.create(db=db, obj_in=player)

@router.get("/{player_id}", response_model=PlayerRead)
def get_player(player_id: int, db: Session = Depends(get_db)):
    db_player = player_crud.get(db=db, id=player_id)
    if not db_player:
        raise HTTPException(status_code=404, detail="Player not found")
    return db_player

@router.get("/", response_model=list[PlayerRead])
def list_players(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return player_crud.get_multi(db=db, skip=skip, limit=limit)
