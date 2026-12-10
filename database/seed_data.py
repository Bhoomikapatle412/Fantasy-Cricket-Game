
from database.db_connection import get_connection
from database.create_tables import create_tables


PLAYERS = [
    ("Virat Kohli", "Batsman", 10),
    ("Rohit Sharma", "Batsman", 10),
    ("Shubman Gill", "Batsman", 9),
    ("Suryakumar Yadav", "Batsman", 9),
    ("KL Rahul", "Wicketkeeper", 9),
    ("Rishabh Pant", "Wicketkeeper", 8),
    ("Hardik Pandya", "All-rounder", 9),
    ("Ravindra Jadeja", "All-rounder", 9),
    ("Axar Patel", "All-rounder", 8),
    ("Washington Sundar", "All-rounder", 7),
    ("Jasprit Bumrah", "Bowler", 10),
    ("Mohammed Shami", "Bowler", 9),
    ("Mohammed Siraj", "Bowler", 8),
    ("Kuldeep Yadav", "Bowler", 8),
    ("Arshdeep Singh", "Bowler", 8),
    ("Yuzvendra Chahal", "Bowler", 8),
]


# Match name, player, runs, balls, fours, sixes,
# overs, maidens, runs conceded, wickets, catches, stumpings, run outs
MATCH_PERFORMANCES = [
    ("India vs Australia", "Virat Kohli", 85, 65, 8, 2, 0, 0, 0, 0, 1, 0, 0),
    ("India vs Australia", "Rohit Sharma", 45, 30, 5, 2, 0, 0, 0, 0, 0, 0, 0),
    ("India vs Australia", "Shubman Gill", 65, 55, 6, 1, 0, 0, 0, 0, 0, 0, 0),
    ("India vs Australia", "Suryakumar Yadav", 35, 20, 3, 2, 0, 0, 0, 0, 0, 0, 0),
    ("India vs Australia", "KL Rahul", 25, 22, 2, 0, 0, 0, 0, 0, 2, 0, 0),
    ("India vs Australia", "Rishabh Pant", 15, 10, 1, 1, 0, 0, 0, 0, 0, 1, 0),
    ("India vs Australia", "Hardik Pandya", 30, 15, 2, 2, 4, 0, 28, 1, 1, 0, 0),
    ("India vs Australia", "Ravindra Jadeja", 20, 18, 2, 0, 6, 1, 30, 2, 1, 0, 1),
    ("India vs Australia", "Axar Patel", 12, 10, 1, 0, 4, 0, 25, 1, 0, 0, 0),
    ("India vs Australia", "Washington Sundar", 8, 7, 1, 0, 2, 0, 12, 0, 0, 0, 0),
    ("India vs Australia", "Jasprit Bumrah", 5, 4, 0, 0, 8, 2, 35, 3, 0, 0, 0),
    ("India vs Australia", "Mohammed Shami", 2, 3, 0, 0, 8, 1, 40, 2, 1, 0, 0),
    ("India vs Australia", "Mohammed Siraj", 1, 2, 0, 0, 8, 0, 42, 1, 0, 0, 0),
    ("India vs Australia", "Kuldeep Yadav", 0, 1, 0, 0, 8, 0, 32, 2, 0, 0, 0),
    ("India vs Australia", "Arshdeep Singh", 3, 2, 0, 0, 8, 1, 38, 1, 0, 0, 0),
    ("India vs Australia", "Yuzvendra Chahal", 0, 0, 0, 0, 4, 0, 20, 1, 0, 0, 0),

    ("India vs England", "Virat Kohli", 105, 90, 10, 3, 0, 0, 0, 0, 0, 0, 0),
    ("India vs England", "Rohit Sharma", 55, 40, 6, 2, 0, 0, 0, 0, 0, 0, 0),
    ("India vs England", "Shubman Gill", 30, 35, 3, 0, 0, 0, 0, 0, 0, 0, 0),
    ("India vs England", "Suryakumar Yadav", 60, 35, 5, 3, 0, 0, 0, 0, 0, 0, 0),
    ("India vs England", "KL Rahul", 40, 38, 4, 0, 0, 0, 0, 0, 1, 0, 0),
    ("India vs England", "Rishabh Pant", 22, 15, 2, 1, 0, 0, 0, 0, 1, 1, 0),
    ("India vs England", "Hardik Pandya", 35, 20, 3, 2, 5, 0, 35, 2, 0, 0, 0),
    ("India vs England", "Ravindra Jadeja", 18, 20, 1, 0, 6, 1, 25, 1, 1, 0, 0),
    ("India vs England", "Axar Patel", 15, 12, 1, 1, 5, 0, 30, 1, 0, 0, 0),
    ("India vs England", "Washington Sundar", 10, 8, 1, 0, 4, 0, 22, 1, 0, 0, 0),
    ("India vs England", "Jasprit Bumrah", 3, 4, 0, 0, 8, 2, 25, 4, 1, 0, 0),
    ("India vs England", "Mohammed Shami", 0, 1, 0, 0, 8, 1, 35, 2, 0, 0, 0),
    ("India vs England", "Mohammed Siraj", 4, 3, 0, 0, 8, 0, 40, 1, 0, 0, 0),
    ("India vs England", "Kuldeep Yadav", 2, 3, 0, 0, 8, 0, 28, 2, 0, 0, 0),
    ("India vs England", "Arshdeep Singh", 1, 2, 0, 0, 8, 1, 32, 1, 0, 0, 0),
    ("India vs England", "Yuzvendra Chahal", 0, 0, 0, 0, 4, 0, 18, 2, 0, 0, 0),
]


def seed_database():
    create_tables()

    connection = get_connection()
    cursor = connection.cursor()

    # Avoid duplicate entries when the script is run again.
    cursor.executemany("""
        INSERT OR IGNORE INTO players (player, ctg, value)
        VALUES (?, ?, ?)
    """, PLAYERS)

    for player, category, value in PLAYERS:
        cursor.execute("""
            INSERT OR IGNORE INTO stats
            (player, matches, runs, "100s", "50s", value, ctg)
            VALUES (?, 2, 0, 0, 0, ?, ?)
        """, (player, value, category))

    cursor.executemany("""
        INSERT OR IGNORE INTO "match"
        (match_name, player, scored, faced, fours, sixes,
         bowled, maiden, given, wkts, catches, stumping, ro)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, MATCH_PERFORMANCES)

    # Update aggregate statistics from the match records.
    cursor.execute("""
        UPDATE stats
        SET runs = (
            SELECT COALESCE(SUM(scored), 0)
            FROM "match"
            WHERE "match".player = stats.player
        ),
        "100s" = (
            SELECT COUNT(*)
            FROM "match"
            WHERE "match".player = stats.player
            AND scored >= 100
        ),
        "50s" = (
            SELECT COUNT(*)
            FROM "match"
            WHERE "match".player = stats.player
            AND scored >= 50 AND scored < 100
        )
    """)

    connection.commit()
    connection.close()

    print("Sample cricket data inserted successfully.")


if __name__ == "__main__":
    seed_database()
