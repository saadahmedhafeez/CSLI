from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from .base import CommonFieldsSchema

class MatchBase(BaseModel):
    tournament_id: int
    team1_id: int
    team2_id: int
    venue: Optional[str] = None
    start_time: Optional[datetime] = None
    status: str = "scheduled"

class MatchCreate(MatchBase):
    pass

class MatchRead(MatchBase, CommonFieldsSchema):
    pass
