
from database.db_connection import get_connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    # 1. Players master table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            player_id INTEGER PRIMARY KEY AUTOINCREMENT,
            player TEXT UNIQUE NOT NULL,
            ctg TEXT NOT NULL CHECK (
                ctg IN ('Batsman', 'Bowler', 'All-rounder', 'Wicketkeeper')
            ),
            value REAL NOT NULL CHECK (value > 0)
        )
    """)

    # 2. Match performance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS "match" (
            match_id INTEGER PRIMARY KEY AUTOINCREMENT,
            match_name TEXT NOT NULL,
            player TEXT NOT NULL,
            scored INTEGER DEFAULT 0 CHECK (scored >= 0),
            faced INTEGER DEFAULT 0 CHECK (faced >= 0),
            fours INTEGER DEFAULT 0 CHECK (fours >= 0),
            sixes INTEGER DEFAULT 0 CHECK (sixes >= 0),
            bowled REAL DEFAULT 0 CHECK (bowled >= 0),
            maiden INTEGER DEFAULT 0 CHECK (maiden >= 0),
            given INTEGER DEFAULT 0 CHECK (given >= 0),
            wkts INTEGER DEFAULT 0 CHECK (wkts >= 0),
            catches INTEGER DEFAULT 0 CHECK (catches >= 0),
            stumping INTEGER DEFAULT 0 CHECK (stumping >= 0),
            ro INTEGER DEFAULT 0 CHECK (ro >= 0),
            UNIQUE(match_name, player),
            FOREIGN KEY (player) REFERENCES players(player)
        )
    """)

    # 3. Player statistics table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stats (
            player TEXT PRIMARY KEY,
            matches INTEGER DEFAULT 0,
            runs INTEGER DEFAULT 0,
            "100s" INTEGER DEFAULT 0,
            "50s" INTEGER DEFAULT 0,
            value REAL NOT NULL,
            ctg TEXT NOT NULL,
            FOREIGN KEY (player) REFERENCES players(player)
        )
    """)

    # 4. Fantasy teams table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teams (
            team_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            players TEXT NOT NULL,
            value REAL NOT NULL DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()

    print("All four database tables created successfully.")


if __name__ == "__main__":
    create_tables()
