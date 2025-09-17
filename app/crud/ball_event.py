from .base import CRUDBase
from ..models.ball_event import BallEvent
from ..schemas.ball_event import BallEventCreate

ball_event_crud = CRUDBase[BallEvent, BallEventCreate](BallEvent)
