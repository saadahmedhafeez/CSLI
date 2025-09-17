from pydantic import BaseModel
from typing import Optional
from .base import CommonFieldsSchema

class BallEventBase(BaseModel):
    innings_id: int
    over: int
    ball_number: int
    batsman_id: Optional[int] = None
    bowler_id: Optional[int] = None
    runs: int = 0
    extra_type: Optional[str] = None
    wicket_type: Optional[str] = None
    commentary: Optional[str] = None

class BallEventCreate(BallEventBase):
    pass

class BallEventRead(BallEventBase, CommonFieldsSchema):
    pass
