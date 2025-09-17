from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .common import CommonFields

class Innings(CommonFields):
    __tablename__ = "innings"

    match_id = Column(Integer, ForeignKey("matches.id"), nullable=False)
    batting_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    bowling_team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)

    runs = Column(Integer, default=0)
    wickets = Column(Integer, default=0)
    overs = Column(Integer, default=0)
    extras = Column(Integer, default=0)

    match = relationship("Match", back_populates="innings")
    balls = relationship("BallEvent", back_populates="innings")