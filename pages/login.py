# pages/login.py
from PySide6.QtWidgets import (
    QMainWindow, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox, QComboBox, QWidget, QHBoxLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from pages.member import MemberDashboard


class LoginWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.setWindowTitle("Connexion - TGD Club")
        self.resize(400, 400)
        self.app = app
        self.init_ui()

    def init_ui(self):
        # Conteneur principal
        container = QWidget()
        layout = QVBoxLayout(container)

        # Logo centré
        self.logo = QLabel()
        self.logo.setPixmap(QPixmap("logo.jpg").scaledToWidth(120, Qt.SmoothTransformation))
        self.logo.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.logo)

        # Titre centré
        title = QLabel("<h2>Connexion</h2>")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Champs de connexion
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        self.email_input.setStyleSheet("""
            padding: 10px;
            border-radius: 4px;
            border: 1px solid #555;
            font-size: 14px;
        """)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Mot de passe")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("""
            padding: 10px;
            border-radius: 4px;
            border: 1px solid #555;
            font-size: 14px;
        """)

        self.role_combo = QComboBox()
        self.role_combo.addItems(["membre", "admin"])
        self.role_combo.setStyleSheet("""
            padding: 10px;
            border-radius: 4px;
            border: 1px solid #555;
            font-size: 14px;
        """)

        login_btn = QPushButton("Se connecter")
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #388e3c;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #1b5e20;
            }
        """)
        login_btn.clicked.connect(self.handle_login)

        # Ajout des champs au layout
        layout.addWidget(QLabel("Email"))
        layout.addWidget(self.email_input)
        layout.addWidget(QLabel("Mot de passe"))
        layout.addWidget(self.password_input)
        layout.addWidget(QLabel("Rôle"))
        layout.addWidget(self.role_combo)
        layout.addWidget(login_btn)

        # Appliquer le style global (dark mode)
        self.setStyleSheet("""
            background-color: #1e1e1e;
            color: white;
            font-family: Arial;
            font-size: 14px;
        """)

        # Centrer les éléments
        layout.setAlignment(Qt.AlignTop | Qt.AlignHCenter)

        container.setLayout(layout)
        self.setCentralWidget(container)

    def handle_login(self):
        email = self.email_input.text()
        password = self.password_input.text()
        role = self.role_combo.currentText()

        user = self.app.auth.verify_user(email, password, role)

        if user:
            QMessageBox.information(self, "Succès", f"Bienvenue {user[1]}!")
            if role == "admin":
                self.app.stacked_widget.setCurrentIndex(1)
            else:
                self.app.member_page = MemberDashboard(self.app.db, user_id=user[0])
                self.app.stacked_widget.addWidget(self.app.member_page)
                self.app.stacked_widget.setCurrentIndex(2)
        else:
            QMessageBox.critical(self, "Erreur", "Identifiants incorrects.")