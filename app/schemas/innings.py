from pydantic import BaseModel
from .base import CommonFieldsSchema

class InningsBase(BaseModel):
    match_id: int
    batting_team_id: int
    bowling_team_id: int
    runs: int = 0
    wickets: int = 0
    overs: int = 0
    extras: int = 0

class InningsCreate(InningsBase):
    pass

class InningsRead(InningsBase, CommonFieldsSchema):
    pass
