
from database.db_connection import get_connection


def calculate_player_score(performance):
    """
    Calculate fantasy points for one player's match performance.
    """

    score = 0
    breakdown = {}

    # -------------------------
    # BATTING POINTS
    # -------------------------

    runs = performance["scored"]
    balls = performance["faced"]
    fours = performance["fours"]
    sixes = performance["sixes"]

    batting_points = runs // 2

    if runs >= 100:
        batting_points += 10
    elif runs >= 50:
        batting_points += 5

    strike_rate = (runs / balls * 100) if balls > 0 else 0

    if 80 <= strike_rate <= 100:
        batting_points += 2
    elif strike_rate > 100:
        batting_points += 4

    batting_points += fours
    batting_points += sixes * 2

    breakdown["Batting"] = batting_points

    # -------------------------
    # BOWLING POINTS
    # -------------------------

    wickets = performance["wkts"]
    overs = performance["bowled"]
    runs_given = performance["given"]

    bowling_points = wickets * 10

    if wickets >= 5:
        bowling_points += 10
    elif wickets >= 3:
        bowling_points += 5

    economy_rate = (
        runs_given / overs if overs > 0 else None
    )

    if economy_rate is not None:

        if 2 <= economy_rate < 3.5:
            bowling_points += 7
        elif 3.5 <= economy_rate <= 4.5:
            bowling_points += 4
        elif economy_rate < 2:
            bowling_points += 10

    breakdown["Bowling"] = bowling_points

    # -------------------------
    # FIELDING POINTS
    # -------------------------

    fielding_points = (
        performance["catches"] * 10
        + performance["stumping"] * 10
        + performance["ro"] * 10
    )

    breakdown["Fielding"] = fielding_points

    # -------------------------
    # TOTAL POINTS
    # -------------------------

    total = sum(breakdown.values())

    return {
        "total": total,
        "breakdown": breakdown,
        "strike_rate": round(strike_rate, 2),
        "economy_rate": (
            round(economy_rate, 2)
            if economy_rate is not None else None
        )
    }


def get_available_matches():
    """Return all available match names."""

    connection = get_connection()

    try:
        matches = connection.execute(
            """
            SELECT DISTINCT match_name
            FROM "match"
            ORDER BY match_name
            """
        ).fetchall()

        return [row["match_name"] for row in matches]

    finally:
        connection.close()


def calculate_team_score(player_names, match_name):
    """Calculate the total fantasy score for a saved team."""

    connection = get_connection()

    try:
        results = []

        for player_name in player_names:

            performance = connection.execute(
                """
                SELECT *
                FROM "match"
                WHERE match_name = ? AND player = ?
                """,
                (match_name, player_name)
            ).fetchone()

            if performance is None:
                continue

            player_score = calculate_player_score(performance)

            results.append({
                "player": player_name,
                "total": player_score["total"],
                "breakdown": player_score["breakdown"]
            })

        total_score = sum(
            result["total"] for result in results
        )

        return {
            "match": match_name,
            "players": results,
            "total": total_score
        }

    finally:
        connection.close()
