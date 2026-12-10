
import sys
from pathlib import Path

from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget


BASE_DIR = Path(__file__).resolve().parent
UI_DIR = BASE_DIR / "ui"


class FantasyCricketApp(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi(str(UI_DIR / "main_window.ui"), self)

        # Disable player selection until a team is created.
        self.findChild(QWidget, "availablePlayersGroup").setEnabled(False)
        self.findChild(QWidget, "selectedPlayersGroup").setEnabled(False)
        self.evaluateScoreButton.setEnabled(False)

        self.teamStatusLabel.setText("No team selected")
        self.instructionLabel.setText(
            "Create a new team to begin selecting players."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = FantasyCricketApp()
    window.show()

    sys.exit(app.exec_())
