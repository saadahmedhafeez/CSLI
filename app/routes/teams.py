from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..crud.team import team_crud
from ..schemas.team import TeamCreate, TeamRead
from ..utils.responses import success, created, not_found, error_message

router = APIRouter(prefix="/teams", tags=["Teams"])


@router.post("/")
def create_team(team: TeamCreate, db: Session = Depends(get_db)):
    try:
        new_team = team_crud.create(db=db, obj_in=team)
        # Pydantic v2 serialization
        return created(TeamRead.model_validate(new_team, from_attributes=True).model_dump())
    except Exception as e:
        return error_message(str(e))


@router.get("/{team_id}")
def get_team(team_id: int, db: Session = Depends(get_db)):
    db_team = team_crud.get(db=db, id=team_id)
    if not db_team:
        return not_found("Team")
    return success(TeamRead.model_validate(db_team, from_attributes=True).model_dump())


@router.get("/")
def list_teams(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    teams = team_crud.get_multi(db=db, skip=skip, limit=limit)
    serialized = [TeamRead.model_validate(t, from_attributes=True).model_dump(mode="json") for t in teams]
    return success(serialized)
