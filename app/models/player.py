from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .common import CommonFields

class Player(CommonFields):
    __tablename__ = "players"

    name = Column(String, index=True, nullable=False)
    role = Column(String, nullable=True)  # batsman, bowler, all-rounder
    team_id = Column(Integer, ForeignKey("teams.id"))

    team = relationship("Team", back_populates="players")
