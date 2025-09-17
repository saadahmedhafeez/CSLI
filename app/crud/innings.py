from .base import CRUDBase
from ..models.innings import Innings
from ..schemas.innings import InningsCreate

innings_crud = CRUDBase[Innings, InningsCreate](Innings)
