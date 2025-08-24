# pages/add_event_dialog.py

from PySide6.QtWidgets import QDialog, QMessageBox
from ui.add_event_dialog_ui import Ui_AddEventDialog
from core.database import Database

class AddEventDialog(QDialog, Ui_AddEventDialog):
    def __init__(self, db: Database, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.db = db

        # Fixer l'auteur_id à 9 (administrateur connecté)
        self.auteur_id = 9

        # Connexion du bouton OK
        self.buttonBox.accepted.connect(self.save_event)

    def save_event(self):
        titre = self.titre_input.text()
        date = self.date_input.date().toString("yyyy-MM-dd")
        description = self.description_input.toPlainText()

        if not titre or not description:
            QMessageBox.warning(self, "Erreur", "Tous les champs sont obligatoires.")
            return

        query = """
            INSERT INTO events (titre, date, description, auteur_id, date_creation)
            VALUES (%s, %s, %s, %s, NOW())
        """

        try:
            self.db.execute_query(query, (titre, date, description, self.auteur_id))
            QMessageBox.information(self, "Succès", "Événement ajouté avec succès.")
        except Exception as e:
            QMessageBox.critical(self, "Erreur SQL", f"Impossible d'ajouter l'événement.\n{str(e)}")