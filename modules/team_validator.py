
MAX_PLAYERS = 11
MAX_POINTS = 100

CATEGORY_LIMITS = {
    "Batsman": (3, 5),
    "Wicketkeeper": (1, 1),
    "All-rounder": (1, 3),
    "Bowler": (3, 5)
}


def validate_player_addition(selected_players, new_player):
    """Validate whether a player can be added."""

    if any(
        player["player"] == new_player["player"]
        for player in selected_players
    ):
        return False, "This player is already selected."

    if len(selected_players) >= MAX_PLAYERS:
        return False, "A team cannot contain more than 11 players."

    category = new_player["ctg"]

    category_count = sum(
        player["ctg"] == category
        for player in selected_players
    )

    if category_count >= CATEGORY_LIMITS[category][1]:
        return False, (
            f"You can select a maximum of "
            f"{CATEGORY_LIMITS[category][1]} {category}(s)."
        )

    current_value = sum(
        player["value"] for player in selected_players
    )

    if current_value + new_player["value"] > MAX_POINTS:
        return False, "You have exceeded the 100-credit limit."

    return True, "Player can be added."


def validate_complete_team(selected_players):
    """Validate the complete fantasy team before saving."""

    if len(selected_players) != MAX_PLAYERS:
        return False, "Your team must contain exactly 11 players."

    for category, (minimum, maximum) in CATEGORY_LIMITS.items():

        count = sum(
            player["ctg"] == category
            for player in selected_players
        )

        if count < minimum or count > maximum:
            return False, (
                f"Your team must contain between "
                f"{minimum} and {maximum} {category}(s)."
            )

    total_value = sum(
        player["value"] for player in selected_players
    )

    if total_value > MAX_POINTS:
        return False, "Your team exceeds the 100-credit limit."

    return True, "Your team is valid."
