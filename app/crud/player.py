from .base import CRUDBase
from ..models.player import Player
from ..schemas.player import PlayerCreate

player_crud = CRUDBase[Player, PlayerCreate](Player)
