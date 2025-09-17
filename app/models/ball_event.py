from sqlalchemy import Column, Integer, String, ForeignKey
from .common import CommonFields

class BallEvent(CommonFields):
    __tablename__ = "ball_events"

    innings_id = Column(Integer, ForeignKey("innings.id"), nullable=False)
    over = Column(Integer, nullable=False)
    ball_number = Column(Integer, nullable=False)
    batsman_id = Column(Integer, ForeignKey("players.id"))
    bowler_id = Column(Integer, ForeignKey("players.id"))
    runs = Column(Integer, default=0)
    extra_type = Column(String, nullable=True)   # wide, no-ball, bye, leg-bye
    wicket_type = Column(String, nullable=True)  # bowled, caught, runout, etc.
    commentary = Column(String, nullable=True)
