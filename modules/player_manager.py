
from database.db_connection import get_connection


def get_players_by_category(category):
    """Return all players belonging to a category."""

    connection = get_connection()

    players = connection.execute(
        """
        SELECT player, ctg, value
        FROM players
        WHERE ctg = ?
        ORDER BY player
        """,
        (category,)
    ).fetchall()

    connection.close()

    return [dict(player) for player in players]


def get_player_by_name(player_name):
    """Return details of a player using their name."""

    connection = get_connection()

    player = connection.execute(
        """
        SELECT player, ctg, value
        FROM players
        WHERE player = ?
        """,
        (player_name,)
    ).fetchone()

    connection.close()

    return dict(player) if player else None
