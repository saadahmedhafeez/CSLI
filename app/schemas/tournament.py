from pydantic import BaseModel
from typing import Optional
from .base import CommonFieldsSchema

class TournamentBase(BaseModel):
    name: str
    logo: Optional[str] = None
    sponsor: Optional[str] = None

class TournamentCreate(TournamentBase):
    pass

class TournamentRead(TournamentBase, CommonFieldsSchema):
    pass
