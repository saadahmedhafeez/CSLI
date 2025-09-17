from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from .common import CommonFields

class Tournament(CommonFields):
    __tablename__ = "tournaments"

    name = Column(String, unique=True, index=True, nullable=False)
    logo = Column(String, nullable=True)
    sponsor = Column(String, nullable=True)
    location = Column(String, nullable=True)
    season = Column(String, nullable=True)  # ✅ Added column

    teams = relationship("Team", backref="tournament")
    matches = relationship("Match", backref="tournament")
