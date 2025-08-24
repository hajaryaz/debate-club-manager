# pages/add_member_dialog.py
from core.database import Database
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QComboBox, QLabel, QMessageBox


class AddMemberDialog(QDialog):
    def __init__(self, parent=None, db: Database = None):
        super().__init__(parent)
        self.db = db
        self.setWindowTitle("Ajouter un Membre")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Nom d'utilisateur")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Téléphone")

        self.section_combo = QComboBox()
        self.section_combo.addItems(["FR", "ENG", "AR"])

        save_btn = QPushButton("Enregistrer")
        save_btn.clicked.connect(self.save_member)

        layout.addWidget(QLabel("Nom d'utilisateur"))
        layout.addWidget(self.username_input)
        layout.addWidget(QLabel("Email"))
        layout.addWidget(self.email_input)
        layout.addWidget(QLabel("Téléphone"))
        layout.addWidget(self.phone_input)
        layout.addWidget(QLabel("Section"))
        layout.addWidget(self.section_combo)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def save_member(self):
        username = self.username_input.text()
        email = self.email_input.text()
        phone = self.phone_input.text()
        section = self.section_combo.currentText()

        if not username or not email:
            QMessageBox.warning(self, "Erreur", "Le nom et l'email sont obligatoires.")
            return

        insert_query = """
        INSERT INTO utilisateurs (username, email, password, role, phone, section, verified)
        VALUES (%s, %s, %s, %s, %s, %s, TRUE)
        """

        default_password = self.db.hash_password("password")  # Mot de passe par défaut

        try:
            self.db.execute_query(insert_query, (
                username,
                email,
                default_password,
                "membre",
                phone,
                section
            ))
            QMessageBox.information(self, "Succès", "Membre ajouté avec succès.")
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Impossible d’ajouter le membre : {str(e)}")