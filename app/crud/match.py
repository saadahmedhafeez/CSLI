from .base import CRUDBase
from ..models.match import Match
from ..schemas.match import MatchCreate

match_crud = CRUDBase[Match, MatchCreate](Match)
