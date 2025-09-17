from .base import CRUDBase
from ..models.points_table import PointsTable
from ..schemas.points_table import PointsTableCreate

points_table_crud = CRUDBase[PointsTable, PointsTableCreate](PointsTable)
