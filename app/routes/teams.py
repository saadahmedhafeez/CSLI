from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.team import TeamCreate, TeamRead
from ..crud.team import team_crud

router = APIRouter(prefix="/teams", tags=["Teams"])

@router.post("/", response_model=TeamRead)
def create_team(team: TeamCreate, db: Session = Depends(get_db)):
    return team_crud.create(db=db, obj_in=team)

@router.get("/{team_id}", response_model=TeamRead)
def get_team(team_id: int, db: Session = Depends(get_db)):
    db_team = team_crud.get(db=db, id=team_id)
    if not db_team:
        raise HTTPException(status_code=404, detail="Team not found")
    return db_team

@router.get("/", response_model=list[TeamRead])
def list_teams(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return team_crud.get_multi(db=db, skip=skip, limit=limit)
