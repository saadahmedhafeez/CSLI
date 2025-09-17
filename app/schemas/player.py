from pydantic import BaseModel
from typing import Optional
from .base import CommonFieldsSchema

class PlayerBase(BaseModel):
    name: str
    role: Optional[str] = None  # batsman, bowler, all-rounder

class PlayerCreate(PlayerBase):
    team_id: int

class PlayerRead(PlayerBase, CommonFieldsSchema):
    team_id: int
