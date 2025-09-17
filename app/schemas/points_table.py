from pydantic import BaseModel
from .base import CommonFieldsSchema

class PointsTableBase(BaseModel):
    tournament_id: int
    team_id: int
    matches_played: int = 0
    wins: int = 0
    losses: int = 0
    points: int = 0
    net_run_rate: int = 0

class PointsTableCreate(PointsTableBase):
    pass

class PointsTableRead(PointsTableBase, CommonFieldsSchema):
    pass
