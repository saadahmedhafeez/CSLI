from sqlalchemy import Column, Integer, ForeignKey
from .common import CommonFields

class PointsTable(CommonFields):
    __tablename__ = "points_table"

    tournament_id = Column(Integer, ForeignKey("tournaments.id"), nullable=False)
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)

    matches_played = Column(Integer, default=0)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    points = Column(Integer, default=0)
    net_run_rate = Column(Integer, default=0)
