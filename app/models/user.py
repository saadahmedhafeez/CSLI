from sqlalchemy import Column, String, Enum
import enum
from .common import CommonFields

class UserRole(str, enum.Enum):
    admin = "admin"
    scorer = "scorer"
    viewer = "viewer"

class User(CommonFields):
    __tablename__ = "users"

    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.viewer, nullable=False)
