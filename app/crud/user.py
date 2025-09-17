from .base import CRUDBase
from ..models.user import User
from ..schemas.user import UserCreate

user_crud = CRUDBase[User, UserCreate](User)
