# pages/add_competition_dialog.py
from core.database import Database
from PySide6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
from PySide6.QtWidgets import QDialog

class AddCompetitionDialog(QDialog):
    def __init__(self, db: Database, parent=None):
        super().__init__(parent)
        self.db = db
        self.setWindowTitle("Ajouter une Compétition")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Titre de la compétition")

        self.date_input = QLineEdit()
        self.date_input.setPlaceholderText("Date (YYYY-MM-DD)")

        self.location_input = QLineEdit()
        self.location_input.setPlaceholderText("Lieu")

        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Description")

        save_btn = QPushButton("Enregistrer")
        save_btn.clicked.connect(self.save_competition)

        layout.addWidget(QLabel("Titre"))
        layout.addWidget(self.title_input)
        layout.addWidget(QLabel("Date"))
        layout.addWidget(self.date_input)
        layout.addWidget(QLabel("Lieu"))
        layout.addWidget(self.location_input)
        layout.addWidget(QLabel("Description"))
        layout.addWidget(self.description_input)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def save_competition(self):
        title = self.title_input.text()
        date = self.date_input.text()
        location = self.location_input.text()
        description = self.description_input.text()

        if not title or not date or not location:
            QMessageBox.warning(self, "Erreur", "Les champs Titre, Date et Lieu sont obligatoires.")
            return

        query = """
        INSERT INTO competitions (titre, date, lieu, description, auteur_id, date_creation)
        VALUES (%s, %s, %s, %s, %s, CURDATE())
        """

        try:
            auteur_id = 9  # Remplace par l'ID de l'utilisateur connecté si possible
            self.db.execute_query(query, (title, date, location, description, auteur_id))
            QMessageBox.information(self, "Succès", "Compétition ajoutée avec succès.")
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Impossible d'ajouter la compétition : {str(e)}")