from pydantic import BaseModel
from typing import Optional
from .base import CommonFieldsSchema

class TeamBase(BaseModel):
    name: str
    logo: Optional[str] = None

class TeamCreate(TeamBase):
    tournament_id: int

class TeamRead(TeamBase, CommonFieldsSchema):
    tournament_id: int
