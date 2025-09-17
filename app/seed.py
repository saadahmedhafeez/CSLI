from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import user, team, player, tournament, match


def seed_data():
    db: Session = SessionLocal()

    # ✅ Users
    if not db.query(user.User).filter_by(email="admin@example.com").first():
        user1 = user.User(username="admin", email="admin@example.com", password_hash="admin", role="admin")
        db.add(user1)

    if not db.query(user.User).filter_by(email="scorer1@example.com").first():
        user2 = user.User(username="scorer1", email="scorer1@example.com", password_hash="scorer", role="scorer")
        db.add(user2)

    db.commit()

    # ✅ Tournament
    t1 = db.query(tournament.Tournament).filter_by(name="CSLI Premier League", season="2025").first()
    if not t1:
        t1 = tournament.Tournament(name="CSLI Premier League", location="Karachi", season="2025")
        db.add(t1)
        db.commit()
        db.refresh(t1)

    # ✅ Teams
    team1 = db.query(team.Team).filter_by(name="Karachi Kings", tournament_id=t1.id).first()
    if not team1:
        team1 = team.Team(name="Karachi Kings", logo_url="karachi.png", tournament_id=t1.id)
        db.add(team1)

    team2 = db.query(team.Team).filter_by(name="Lahore Lions", tournament_id=t1.id).first()
    if not team2:
        team2 = team.Team(name="Lahore Lions", logo_url="lahore.png", tournament_id=t1.id)
        db.add(team2)

    db.commit()
    db.refresh(team1)
    db.refresh(team2)

    # ✅ Players
    if not db.query(player.Player).filter_by(name="Babar Azam", team_id=team1.id).first():
        db.add(player.Player(name="Babar Azam", role="Batsman", team_id=team1.id))

    if not db.query(player.Player).filter_by(name="Shaheen Afridi", team_id=team2.id).first():
        db.add(player.Player(name="Shaheen Afridi", role="Bowler", team_id=team2.id))

    db.commit()

    # ✅ Match
    if not db.query(match.Match).filter_by(team1_id=team1.id, team2_id=team2.id, tournament_id=t1.id).first():
        match1 = match.Match(tournament_id=t1.id, team1_id=team1.id, team2_id=team2.id, venue="National Stadium")
        db.add(match1)
        db.commit()

    print("✅ Database seeded with sample data!")


if __name__ == "__main__":
    seed_data()
