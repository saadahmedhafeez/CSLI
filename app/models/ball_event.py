from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship
from .common import CommonFields

class BallEvent(CommonFields):
    __tablename__ = "ball_events"

    innings_id = Column(Integer, ForeignKey("innings.id"), nullable=False)
    batsman_id = Column(Integer, ForeignKey("players.id"), nullable=False)
    bowler_id = Column(Integer, ForeignKey("players.id"), nullable=False)
    runs = Column(Integer, default=0)
    extras = Column(Integer, default=0)
    wicket = Column(String, nullable=True)

    innings = relationship("Innings", back_populates="balls")