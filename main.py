# main.py

import sys
from PySide6.QtWidgets import QApplication, QStackedWidget, QMessageBox

# Pages
from pages.login import LoginWindow
from pages.admin import AdminDashboard
from pages.member import MemberDashboard

# Core
from core.auth import AuthSystem
from core.database import Database

# Config
from config import MYSQL_CONFIG


class MainApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.db = Database(MYSQL_CONFIG)
        self.auth = AuthSystem(self.db)

        # Interface principale
        self.stacked_widget = QStackedWidget()

        # Pages
        self.login_window = LoginWindow(self)
        self.admin_page = AdminDashboard(self.db)
        self.member_page = None  # Créé après connexion

        # Ajout des pages au stack
        self.stacked_widget.addWidget(self.login_window)   # Index 0 - Login
        self.stacked_widget.addWidget(self.admin_page)    # Index 1 - Admin

        # Affichage initial
        self.stacked_widget.resize(800, 600)
        self.stacked_widget.setWindowTitle("Club Manager - Connexion")
        self.stacked_widget.show()
        self.stacked_widget.setCurrentIndex(0)

    def run(self):
        return self.app.exec()


if __name__ == "__main__":
    app = MainApp()
    sys.exit(app.run())