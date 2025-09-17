from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.player import PlayerCreate, PlayerRead
from ..crud.player import player_crud
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/players", tags=["Players"])


@router.post("/")
def create_player(player: PlayerCreate, db: Session = Depends(get_db)):
    try:
        new_player = player_crud.create(db=db, obj_in=player)
        return created(new_player)
    except Exception as e:
        return error_message(str(e))


@router.get("/{player_id}")
def get_player(player_id: int, db: Session = Depends(get_db)):
    db_player = player_crud.get(db=db, id=player_id)
    if not db_player:
        return not_found("Player")
    return success(db_player)


@router.get("/")
def list_players(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    players = player_crud.get_multi(db=db, skip=skip, limit=limit)
    return success(players)
