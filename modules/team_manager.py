
import json

from database.db_connection import get_connection


def team_exists(team_name):
    """Check whether a team already exists."""

    connection = get_connection()

    result = connection.execute(
        "SELECT 1 FROM teams WHERE name = ?",
        (team_name,)
    ).fetchone()

    connection.close()

    return result is not None


def get_saved_team_names():
    """Return the names of all saved teams."""

    connection = get_connection()

    teams = connection.execute(
        "SELECT name FROM teams ORDER BY name"
    ).fetchall()

    connection.close()

    return [team["name"] for team in teams]


def save_team(team_name, players, total_value):
    """Save a fantasy team or update an existing team."""

    connection = get_connection()

    try:
        player_data = json.dumps(players)

        connection.execute(
            """
            INSERT INTO teams (name, players, value)
            VALUES (?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                players = excluded.players,
                value = excluded.value
            """,
            (team_name, player_data, total_value)
        )

        connection.commit()

    finally:
        connection.close()


def load_team(team_name):
    """Load a saved fantasy team."""

    connection = get_connection()

    try:
        team = connection.execute(
            """
            SELECT name, players, value
            FROM teams
            WHERE name = ?
            """,
            (team_name,)
        ).fetchone()

        if team is None:
            return None

        return {
            "name": team["name"],
            "players": json.loads(team["players"]),
            "value": team["value"]
        }

    finally:
        connection.close()
