from sqlalchemy import Column, Integer, Boolean, DateTime, func
from ..database import Base

class CommonFields(Base):
    __abstract__ = True  # prevents table creation for this base

    id = Column(Integer, primary_key=True, index=True)
    is_active = Column(Boolean, nullable=False, default=True)  # ✅ Correct
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
