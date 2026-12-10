# Fantasy Cricket Game

A simple desktop-based Fantasy Cricket Game developed using Python, PyQt5, and SQLite.

## Features

- View players by category: Batsman, Bowler, All-rounder, and Wicketkeeper.
- Create and manage a fantasy team.
- Add and remove players from the selected team.
- Build a team of 11 players within a 100-credit budget.
- Validate team selection according to category limits.
- Save and reopen fantasy teams.
- Calculate fantasy points based on match performance.

## Technologies Used

- Python
- PyQt5
- SQLite
- unittest

## Project Structure

```text
Fantasy-Cricket-Game/
├── database/
│   ├── create_tables.py
│   ├── db_connection.py
│   ├── seed_data.py
│   └── fantasy_cricket.db
├── modules/
│   ├── player_manager.py
│   ├── team_manager.py
│   ├── team_validator.py
│   └── score_calculator.py
├── tests/
│   └── test_scoring.py
├── ui/
│   ├── main_window.ui
│   ├── new_team.ui
│   └── evaluate_score.ui
├── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- pip

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Bhoomikapatle412/Fantasy-Cricket-Game.git
   cd Fantasy-Cricket-Game
   ```

2. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install the required package:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Application

Run the following command from the project directory:

```bash
python main.py
```

The repository includes a sample SQLite database. To create the tables and insert the sample data again, run:

```bash
python -m database.seed_data
```

## Run Tests

Run the scoring unit tests with:

```bash
python -m unittest discover -s tests -v
```

## Team Selection Rules

- A team must contain exactly 11 players.
- Select 3–5 batsmen.
- Select exactly 1 wicketkeeper.
- Select 1–3 all-rounders.
- Select 3–5 bowlers.
- The total team value must not exceed 100 credits.

## Scoring

Fantasy points are calculated from players' batting, bowling, and fielding performances using the scoring rules implemented in the application.

## Project Note

This is a sample academic project developed to demonstrate basic Python GUI development, database connectivity, team selection, validation, and score calculation.
