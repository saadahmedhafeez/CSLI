from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .common import CommonFields

class Match(CommonFields):
    __tablename__ = "matches"

    tournament_id = Column(Integer, ForeignKey("tournaments.id"), nullable=False)
    team1_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    team2_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    venue = Column(String, nullable=True)
    start_time = Column(DateTime, nullable=True)
    status = Column(String, default="scheduled")  # scheduled, live, completed

    innings = relationship("Innings", backref="match")
