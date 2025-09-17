from .base import CRUDBase
from ..models.tournament import Tournament
from ..schemas.tournament import TournamentCreate

tournament_crud = CRUDBase[Tournament, TournamentCreate](Tournament)
