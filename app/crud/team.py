from .base import CRUDBase
from ..models.team import Team
from ..schemas.team import TeamCreate

team_crud = CRUDBase[Team, TeamCreate](Team)
