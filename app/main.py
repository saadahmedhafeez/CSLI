from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from .routes import users, teams, players, tournaments, matches, innings, ball_events, points_table

app = FastAPI(title="Cricket Scoring & Live Streaming API")


@app.get("/", response_class=PlainTextResponse)
async def health_check():
    return "status: OK"

# Register routes
app.include_router(users.router)
app.include_router(teams.router)
app.include_router(players.router)
app.include_router(tournaments.router)
app.include_router(matches.router)
app.include_router(innings.router)
app.include_router(ball_events.router)
app.include_router(points_table.router)
