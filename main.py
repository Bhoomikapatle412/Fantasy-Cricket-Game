
import sys
from pathlib import Path

from PyQt5 import uic
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QDialog,
    QListWidgetItem,
    QMessageBox,
    QInputDialog
)

from modules.player_manager import (
    get_players_by_category,
    get_player_by_name
)

from modules.team_manager import (
    team_exists,
    get_saved_team_names,
    save_team,
    load_team
)


BASE_DIR = Path(__file__).resolve().parent
UI_DIR = BASE_DIR / "ui"

MAX_POINTS = 100


class FantasyCricketApp(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi(str(UI_DIR / "main_window.ui"), self)

        self.current_team_name = None
        self.current_category = "Batsman"
        self.selected_players = []

        self.availablePlayersGroup.setEnabled(False)
        self.selectedPlayersGroup.setEnabled(False)
        self.evaluateScoreButton.setEnabled(False)
        self.actionEvaluateScore.setEnabled(False)

        self.availablePointsLabel.setText(str(MAX_POINTS))
        self.usedPointsLabel.setText("0")

        self.connect_signals()

    # ----------------------------------
    # CONNECT BUTTONS AND MENU ACTIONS
    # ----------------------------------

    def connect_signals(self):

        self.actionNewTeam.triggered.connect(self.create_new_team)
        self.actionOpenTeam.triggered.connect(self.open_team)
        self.actionSaveTeam.triggered.connect(self.save_current_team)

        self.availablePlayersList.itemDoubleClicked.connect(
            self.add_player
        )

        self.removePlayerButton.clicked.connect(
            self.remove_player
        )

        self.batsmanRadio.toggled.connect(
            lambda checked: self.load_category("Batsman", checked)
        )

        self.bowlerRadio.toggled.connect(
            lambda checked: self.load_category("Bowler", checked)
        )

        self.allRounderRadio.toggled.connect(
            lambda checked: self.load_category("All-rounder", checked)
        )

        self.wicketkeeperRadio.toggled.connect(
            lambda checked: self.load_category("Wicketkeeper", checked)
        )

    # ----------------------------------
    # CREATE NEW TEAM
    # ----------------------------------

    def create_new_team(self):

        dialog = uic.loadUi(str(UI_DIR / "new_team.ui"))

        dialog.createButton.clicked.connect(dialog.accept)
        dialog.cancelButton.clicked.connect(dialog.reject)

        if dialog.exec_() != QDialog.Accepted:
            return

        team_name = dialog.teamNameInput.text().strip()

        if not team_name:
            QMessageBox.warning(
                self,
                "Invalid Team Name",
                "Please enter a team name."
            )
            return

        if team_exists(team_name):
            QMessageBox.warning(
                self,
                "Team Already Exists",
                "A team with this name already exists."
            )
            return

        self.current_team_name = team_name
        self.selected_players = []

        self.selectedPlayersList.clear()

        self.current_category = "Batsman"
        self.batsmanRadio.setChecked(True)

        self.availablePlayersGroup.setEnabled(True)
        self.selectedPlayersGroup.setEnabled(True)

        self.teamStatusLabel.setText(
            f"Current Team: {team_name}"
        )

        self.instructionLabel.setText(
            "Double-click players to add them to your team."
        )

        self.update_points()
        self.load_players()

    # ----------------------------------
    # LOAD PLAYERS BY CATEGORY
    # ----------------------------------

    def load_category(self, category, checked):

        if not checked:
            return

        self.current_category = category
        self.load_players()

    def load_players(self):

        self.availablePlayersList.clear()

        players = get_players_by_category(
            self.current_category
        )

        selected_names = [
            player["player"]
            for player in self.selected_players
        ]

        for player in players:

            if player["player"] in selected_names:
                continue

            item = QListWidgetItem(
                f'{player["player"]}  |  {player["value"]} points'
            )

            item.setData(
                Qt.UserRole,
                player["player"]
            )

            self.availablePlayersList.addItem(item)

    # ----------------------------------
    # ADD PLAYER
    # ----------------------------------

    def add_player(self, item):

        player_name = item.data(Qt.UserRole)

        player = get_player_by_name(player_name)

        if player is None:
            return

        if any(
            p["player"] == player_name
            for p in self.selected_players
        ):
            return

        current_value = sum(
            p["value"] for p in self.selected_players
        )

        if current_value + player["value"] > MAX_POINTS:

            QMessageBox.warning(
                self,
                "Points Limit Exceeded",
                "You do not have enough available points "
                "to select this player."
            )
            return

        self.selected_players.append(player)

        self.update_selected_players()
        self.update_points()
        self.load_players()

    # ----------------------------------
    # REMOVE PLAYER
    # ----------------------------------

    def remove_player(self):

        selected_item = self.selectedPlayersList.currentItem()

        if selected_item is None:

            QMessageBox.information(
                self,
                "Select Player",
                "Please select a player to remove."
            )
            return

        player_name = selected_item.data(Qt.UserRole)

        self.selected_players = [
            player
            for player in self.selected_players
            if player["player"] != player_name
        ]

        self.update_selected_players()
        self.update_points()
        self.load_players()

    # ----------------------------------
    # UPDATE SELECTED PLAYERS LIST
    # ----------------------------------

    def update_selected_players(self):

        self.selectedPlayersList.clear()

        for player in self.selected_players:

            item = QListWidgetItem(
                f'{player["player"]}  |  {player["value"]} points'
            )

            item.setData(
                Qt.UserRole,
                player["player"]
            )

            self.selectedPlayersList.addItem(item)

    # ----------------------------------
    # UPDATE POINTS
    # ----------------------------------

    def update_points(self):

        used_points = sum(
            player["value"]
            for player in self.selected_players
        )

        available_points = MAX_POINTS - used_points

        self.usedPointsLabel.setText(
            str(used_points)
        )

        self.availablePointsLabel.setText(
            str(available_points)
        )

    # ----------------------------------
    # SAVE TEAM
    # ----------------------------------

    def save_current_team(self):

        if not self.current_team_name:

            QMessageBox.warning(
                self,
                "No Team Selected",
                "Please create or open a team first."
            )
            return

        if not self.selected_players:

            QMessageBox.warning(
                self,
                "Empty Team",
                "Please select at least one player before saving."
            )
            return

        player_names = [
            player["player"]
            for player in self.selected_players
        ]

        total_value = sum(
            player["value"]
            for player in self.selected_players
        )

        try:

            save_team(
                self.current_team_name,
                player_names,
                total_value
            )

            QMessageBox.information(
                self,
                "Team Saved",
                f"Team '{self.current_team_name}' saved successfully."
            )

        except Exception as error:

            QMessageBox.critical(
                self,
                "Save Error",
                f"Unable to save team:\n{error}"
            )

    # ----------------------------------
    # OPEN EXISTING TEAM
    # ----------------------------------

    def open_team(self):

        team_names = get_saved_team_names()

        if not team_names:

            QMessageBox.information(
                self,
                "No Saved Teams",
                "There are no saved teams available."
            )
            return

        team_name, accepted = QInputDialog.getItem(
            self,
            "Open Team",
            "Select a team:",
            team_names,
            0,
            False
        )

        if not accepted:
            return

        team = load_team(team_name)

        if team is None:
            QMessageBox.warning(
                self,
                "Team Not Found",
                "The selected team could not be loaded."
            )
            return

        players = []

        for player_name in team["players"]:

            player = get_player_by_name(player_name)

            if player:
                players.append(player)

        self.current_team_name = team["name"]
        self.selected_players = players

        self.availablePlayersGroup.setEnabled(True)
        self.selectedPlayersGroup.setEnabled(True)

        self.teamStatusLabel.setText(
            f"Current Team: {self.current_team_name}"
        )

        self.update_selected_players()
        self.update_points()
        self.load_players()

    # ----------------------------------
    # APPLICATION ENTRY
    # ----------------------------------


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = FantasyCricketApp()
    window.show()

    sys.exit(app.exec_())
