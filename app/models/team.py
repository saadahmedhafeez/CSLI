from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .common import CommonFields

class Team(CommonFields):
    __tablename__ = "teams"

    name = Column(String, unique=True, index=True, nullable=False)
    logo_url = Column(String, nullable=True)
    tournament_id = Column(Integer, ForeignKey("tournaments.id"), nullable=False)

    players = relationship("Player", back_populates="team")