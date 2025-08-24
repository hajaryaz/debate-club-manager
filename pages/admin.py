# pages/admin.py
from PySide6.QtWidgets import (
    QMainWindow, QLabel, QVBoxLayout, QHBoxLayout,
    QTableWidgetItem, QPushButton, QWidget, QDialog, QTableWidget,
    QDateEdit, QTextEdit, QLineEdit, QTabWidget, QCheckBox
)
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QPixmap
from ui.admin_dashboard_ui import Ui_AdminDashboard
from core.database import Database
from datetime import datetime, timedelta, date
from PySide6.QtWidgets import QMessageBox


class AdminDashboard(QMainWindow, Ui_AdminDashboard):
    def __init__(self, db: Database):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Admin Dashboard")
        self.db = db

        # Fond noir + texte blanc
        self.setStyleSheet("""
            background-color: #1e1e1e;
            color: white;
            font-family: Arial;
        """)

        # Créer le conteneur principal et le layout
        container = QWidget()
        self.main_layout = QVBoxLayout(container)

        # Logo centré
        self.logo = QLabel()
        self.logo.setPixmap(QPixmap("logo.jpg").scaledToHeight(80))
        self.logo.setAlignment(Qt.AlignCenter)
        self.main_layout.addWidget(self.logo)

        # Titre central "Welcome to TGD App"
        self.title_label = QLabel("<h2>Bienvenue à TGD App</h2>")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("font-size: 20px; font-weight: bold;")
        self.main_layout.addWidget(self.title_label)

        # Onglets principaux
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabBar::tab { background: #2a2a2a; padding: 10px; }
            QTabBar::tab:selected { background: #3a3a3a; }
        """)
        self.main_layout.addWidget(self.tabs)

        # Onglet : Membres
        self.tab_members = QWidget()
        self.tab_members.setLayout(self.build_members_tab())
        self.tabs.addTab(self.tab_members, "Membres")

        # Onglet : Événements
        self.tab_events = QWidget()
        self.tab_events.setLayout(self.build_events_tab())
        self.tabs.addTab(self.tab_events, "Événements")

        # Onglet : Compétitions
        self.tab_competitions = QWidget()
        self.tab_competitions.setLayout(self.build_competitions_tab())
        self.tabs.addTab(self.tab_competitions, "Compétitions")

        # Onglet : Demandes de participation
        self.tab_demandes = QWidget()
        self.tab_demandes.setLayout(self.build_demandes_tab())
        self.tabs.addTab(self.tab_demandes, "Demandes")

        # Charger les données initiales
        self.load_members()
        self.load_events()
        self.load_competitions()
        self.load_demandes_participation()

        # Bouton Déconnexion
        self.logout_btn = QPushButton("Déconnexion")
        self.logout_btn.setStyleSheet(self.button_style("red"))
        self.logout_btn.clicked.connect(self.handle_logout)
        self.main_layout.addWidget(self.logout_btn)

        self.setCentralWidget(container)

    def button_style(self, color="default"):
        if color == "red":
            return """
                QPushButton {
                    background-color: #d32f2f;
                    color: white;
                    padding: 10px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 90px;
                }
                QPushButton:hover {
                    background-color: #b71c1c;
                }
            """
        elif color == "green":
            return """
                QPushButton {
                    background-color: #388e3c;
                    color: white;
                    padding: 10px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 90px;
                }
                QPushButton:hover {
                    background-color: #1b5e20;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #333;
                    color: white;
                    padding: 10px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 90px;
                }
                QPushButton:hover {
                    background-color: #4a4a4a;
                }
            """

    # === TAB MEMBRES ===
    def build_members_tab(self):
        layout = QVBoxLayout()

        # Navigation entre semaines
        week_nav = QHBoxLayout()
        self.prev_week_btn = QPushButton("← Semaine précédente")
        self.next_week_btn = QPushButton("Semaine suivante →")
        self.reset_week_btn = QPushButton("Aujourd'hui")
        for btn in [self.prev_week_btn, self.next_week_btn, self.reset_week_btn]:
            btn.setStyleSheet(self.button_style("default"))
        week_nav.addWidget(self.prev_week_btn)
        week_nav.addWidget(self.next_week_btn)
        week_nav.addWidget(self.reset_week_btn)
        layout.addLayout(week_nav)

        # Tableau membres
        self.members_table = QTableWidget()
        self.members_table.setColumnCount(6)
        headers = ["Nom", "Email", "Section", "Jeudi", "Samedi", "Total"]
        self.members_table.setHorizontalHeaderLabels(headers)
        layout.addWidget(self.members_table)

        # Bouton ajout membre
        self.add_member_btn = QPushButton("Ajouter un membre")
        self.add_member_btn.setStyleSheet(self.button_style("default"))
        layout.addWidget(self.add_member_btn)

        # Connexions
        self.current_week_offset = 0
        self.prev_week_btn.clicked.connect(self.prev_week)
        self.next_week_btn.clicked.connect(self.next_week)
        self.reset_week_btn.clicked.connect(self.reset_to_current_week)
        self.add_member_btn.clicked.connect(self.open_add_member_dialog)

        return layout

    def get_week_days(self, week_offset=0):
        today = datetime.now().date()
        start_of_week = today + timedelta(weeks=week_offset)
        delta_thursday = (3 - start_of_week.weekday()) % 7
        thursday = start_of_week + timedelta(days=delta_thursday)
        saturday = thursday + timedelta(days=2)
        return [thursday, saturday]

    def load_members(self):
        query = "SELECT id, username, email FROM utilisateurs WHERE role = 'membre'"
        members = self.db.fetch_all(query)
        days = self.get_week_days(self.current_week_offset)
        headers = ["Nom", "Email", "Section", days[0].strftime("%d/%m"), days[1].strftime("%d/%m"), "Total"]
        self.members_table.setColumnCount(len(headers))
        self.members_table.setHorizontalHeaderLabels(headers)

        # Style du tableau pour un affichage clair et bordures visibles
        self.members_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #444;
                gridline-color: #555;
                color: white;
                background-color: #2a2a2a;
                font-size: 14px;
            }
            QTableWidget::item {
                border: 1px solid #333;
                padding: 6px;
            }
            QHeaderView::section {
                background-color: #3a3a3a;
                padding: 6px;
                border: 1px solid #666;
                font-weight: bold;
            }
        """)

        if not members:
            self.members_table.setRowCount(0)
            return

        self.members_table.setRowCount(len(members))

        for row, member in enumerate(members):
            member_id, username, email = member
            self.members_table.setItem(row, 0, QTableWidgetItem(username))
            self.members_table.setItem(row, 1, QTableWidgetItem(email))
            section = self.get_member_section(member_id)
            self.members_table.setItem(row, 2, QTableWidgetItem(section or "Non définie"))

            total_present = 0

            for col, day in enumerate(days):
                presence = self.is_present(member_id, day.strftime("%Y-%m-%d"))
                checkbox = QCheckBox()
                checkbox.setChecked(presence)
                checkbox.stateChanged.connect(
                    lambda state, mid=member_id, d=day.strftime("%Y-%m-%d"): self.mark_presence(mid, d, state)
                )
                self.members_table.setCellWidget(row, 3 + col, checkbox)
                if presence:
                    total_present += 1

            total_item = QTableWidgetItem(f"{total_present}/{len(days)}")
            total_item.setTextAlignment(Qt.AlignCenter)
            self.members_table.setItem(row, 5, total_item)

            # Centrer tous les items textuels
            for col in range(3):  # Colonnes textuelles : Nom, Email, Section
                item = self.members_table.item(row, col)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

        # Ajuster la hauteur des lignes pour une meilleure lisibilité
        for row in range(self.members_table.rowCount()):
            self.members_table.setRowHeight(row, 40)

    def is_present(self, member_id, day):
        query = "SELECT est_present FROM presence WHERE id_utilisateur = %s AND date = %s"
        result = self.db.fetch_one(query, (member_id, day))
        return bool(result and result[0])

    def mark_presence(self, member_id, day, state):
        self.db.add_presence(member_id, day, bool(state))

    def get_member_section(self, member_id):
        query = "SELECT section FROM utilisateurs WHERE id = %s"
        result = self.db.fetch_one(query, (member_id,))
        return result[0] if result else None

    def prev_week(self):
        self.current_week_offset -= 1
        self.load_members()

    def next_week(self):
        self.current_week_offset += 1
        self.load_members()

    def reset_to_current_week(self):
        self.current_week_offset = 0
        self.load_members()

    def open_add_member_dialog(self):
        from pages.add_member_dialog import AddMemberDialog
        dialog = AddMemberDialog(self, self.db)
        if dialog.exec() == QDialog.Accepted:
            self.load_members()

    # === TAB ÉVÉNEMENTS ===
    def build_events_tab(self):
        layout = QVBoxLayout()
        self.event_table = QTableWidget()
        self.event_table.setColumnCount(6)
        self.event_table.setHorizontalHeaderLabels(["ID", "Titre", "Date", "Auteur ID", "Description", "Actions"])
        layout.addWidget(self.event_table)

        # Bouton Ajouter
        self.add_event_btn = QPushButton("Ajouter")
        self.add_event_btn.setStyleSheet(self.button_style("default"))
        layout.addWidget(self.add_event_btn)
        self.add_event_btn.clicked.connect(self.open_add_event_dialog)

        return layout

    def load_events(self):
        query = "SELECT id, titre, date, auteur_id, description FROM events ORDER BY date DESC"
        events = self.db.fetch_all(query)
        self.event_table.setRowCount(len(events) if events else 0)

        # Style du tableau
        self.event_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #444;
                gridline-color: #555;
                color: white;
                background-color: #2a2a2a;
                font-size: 14px;
            }
            QTableWidget::item {
                border: 1px solid #333;
                padding: 6px;
            }
            QHeaderView::section {
                background-color: #3a3a3a;
                padding: 6px;
                border: 1px solid #666;
                font-weight: bold;
            }
        """)

        for row, event in enumerate(events):
            event_id, title, date_event, author_id, desc = event
            self.event_table.setItem(row, 0, QTableWidgetItem(str(event_id)))
            self.event_table.setItem(row, 1, QTableWidgetItem(title))
            self.event_table.setItem(row, 2, QTableWidgetItem(
                date_event.strftime("%Y-%m-%d") if isinstance(date_event, date) else str(date_event)))
            self.event_table.setItem(row, 3, QTableWidgetItem(str(author_id)))
            self.event_table.setItem(row, 4, QTableWidgetItem(desc or "Sans description"))

            # Centrer le texte dans chaque cellule
            for i in range(5):
                item = self.event_table.item(row, i)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

            # Colonne Actions
            action_layout = QHBoxLayout()
            edit_btn = QPushButton("Modifier")
            delete_btn = QPushButton("Supprimer")
            edit_btn.setStyleSheet(self.button_style("green"))
            delete_btn.setStyleSheet(self.button_style("red"))
            edit_btn.clicked.connect(lambda _, r=row: self.edit_event_from_row(r))
            delete_btn.clicked.connect(lambda _, r=row: self.delete_event_from_row(r))
            action_layout.addWidget(edit_btn)
            action_layout.addWidget(delete_btn)
            cell_widget = QWidget()
            cell_widget.setLayout(action_layout)
            self.event_table.setCellWidget(row, 5, cell_widget)

        self.event_table.setColumnWidth(5, 160)

        # Ajuster la hauteur des lignes
        for row in range(self.event_table.rowCount()):
            self.event_table.setRowHeight(row, 40)
    def edit_event_from_row(self, row):
        event_id = int(self.event_table.item(row, 0).text())
        title = self.event_table.item(row, 1).text()
        date_str = self.event_table.item(row, 2).text()
        author_id = self.event_table.item(row, 3).text()
        desc = self.event_table.item(row, 4).text()

        dialog = QDialog(self)
        dialog.setWindowTitle("Modifier l'événement")
        form_layout = QVBoxLayout(dialog)

        titre_input = QLineEdit(title)
        date_input = QDateEdit()
        date_input.setDate(QDate.fromString(date_str, "yyyy-MM-dd"))
        desc_input = QTextEdit(desc)
        save_btn = QPushButton("Enregistrer")
        save_btn.setStyleSheet(self.button_style("green"))

        form_layout.addWidget(QLabel("Titre"))
        form_layout.addWidget(titre_input)
        form_layout.addWidget(QLabel("Date"))
        form_layout.addWidget(date_input)
        form_layout.addWidget(QLabel("Description"))
        form_layout.addWidget(desc_input)
        form_layout.addWidget(save_btn)

        def update_db():
            new_titre = titre_input.text()
            new_date = date_input.date().toString("yyyy-MM-dd")
            new_desc = desc_input.toPlainText()
            if not new_titre or not new_desc:
                QMessageBox.warning(dialog, "Erreur", "Le titre et la description sont obligatoires.")
                return
            try:
                self.db.execute_query("""
                    UPDATE events SET titre=%s, date=%s, description=%s WHERE id=%s
                """, (new_titre, new_date, new_desc, event_id))
                self.load_events()
                dialog.accept()
                QMessageBox.information(self, "Succès", "Événement mis à jour.")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible de modifier l'événement.\n{str(e)}")

        save_btn.clicked.connect(update_db)
        dialog.exec()

    def delete_event_from_row(self, row):
        event_id = int(self.event_table.item(row, 0).text())
        reply = QMessageBox.question(self, "Confirmer",
                                    "Êtes-vous sûr de vouloir supprimer cet événement ?",
                                    QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            try:
                self.db.execute_query("DELETE FROM events WHERE id = %s", (event_id,))
                self.load_events()
                QMessageBox.information(self, "Succès", "Événement supprimé.")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible de supprimer l'événement.\n{str(e)}")

    def open_add_event_dialog(self):
        from pages.add_event_dialog import AddEventDialog
        dialog = AddEventDialog(self.db)
        if dialog.exec() == QDialog.Accepted:
            self.load_events()

    # === TAB COMPÉTITIONS ===
    def build_competitions_tab(self):
        layout = QVBoxLayout()
        self.competition_table = QTableWidget()
        self.competition_table.setColumnCount(6)
        self.competition_table.setHorizontalHeaderLabels(["ID", "Titre", "Date", "Lieu", "Auteur ID", "Actions"])
        layout.addWidget(self.competition_table)

        self.add_competition_btn = QPushButton("Ajouter")
        self.add_competition_btn.setStyleSheet(self.button_style("default"))
        layout.addWidget(self.add_competition_btn)
        self.add_competition_btn.clicked.connect(self.open_add_competition_dialog)

        return layout

    def load_competitions(self):
        query = "SELECT id, titre, date, lieu, auteur_id FROM competitions ORDER BY date DESC"
        comps = self.db.fetch_all(query)
        self.competition_table.setRowCount(len(comps) if comps else 0)

        # Style du tableau
        self.competition_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #444;
                gridline-color: #555;
                color: white;
                background-color: #2a2a2a;
                font-size: 14px;
            }
            QTableWidget::item {
                border: 1px solid #333;
                padding: 6px;
            }
            QHeaderView::section {
                background-color: #3a3a3a;
                padding: 6px;
                border: 1px solid #666;
                font-weight: bold;
            }
        """)

        for row, comp in enumerate(comps):
            comp_id, title, comp_date, loc, author_id = comp
            self.competition_table.setItem(row, 0, QTableWidgetItem(str(comp_id)))
            self.competition_table.setItem(row, 1, QTableWidgetItem(title))
            self.competition_table.setItem(row, 2, QTableWidgetItem(
                comp_date.strftime("%Y-%m-%d") if isinstance(comp_date, date) else str(comp_date)))
            self.competition_table.setItem(row, 3, QTableWidgetItem(loc or ""))
            self.competition_table.setItem(row, 4, QTableWidgetItem(str(author_id)))

            # Centrer le texte dans chaque cellule
            for i in range(5):
                item = self.competition_table.item(row, i)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

            # Colonne Actions
            action_layout = QHBoxLayout()
            edit_btn = QPushButton("Modifier")
            delete_btn = QPushButton("Supprimer")
            edit_btn.setStyleSheet(self.button_style("green"))
            delete_btn.setStyleSheet(self.button_style("red"))
            edit_btn.clicked.connect(lambda _, r=row: self.edit_competition_from_row(r))
            delete_btn.clicked.connect(lambda _, r=row: self.delete_competition_from_row(r))
            action_layout.addWidget(edit_btn)
            action_layout.addWidget(delete_btn)
            cell_widget = QWidget()
            cell_widget.setLayout(action_layout)
            self.competition_table.setCellWidget(row, 5, cell_widget)

        self.competition_table.setColumnWidth(5, 160)

        # Ajuster la hauteur des lignes
        for row in range(self.competition_table.rowCount()):
            self.competition_table.setRowHeight(row, 40)

    def edit_competition_from_row(self, row):
        comp_id = int(self.competition_table.item(row, 0).text())
        title = self.competition_table.item(row, 1).text()
        date_str = self.competition_table.item(row, 2).text()
        location = self.competition_table.item(row, 3).text()
        author_id = self.competition_table.item(row, 4).text()

        dialog = QDialog(self)
        dialog.setWindowTitle("Modifier la compétition")
        form_layout = QVBoxLayout(dialog)

        titre_input = QLineEdit(title)
        date_input = QDateEdit()
        date_input.setDate(QDate.fromString(date_str, "yyyy-MM-dd"))
        lieu_input = QLineEdit(location)
        auteur_input = QLineEdit(author_id)
        save_btn = QPushButton("Enregistrer")
        save_btn.setStyleSheet(self.button_style("green"))

        form_layout.addWidget(QLabel("Titre"))
        form_layout.addWidget(titre_input)
        form_layout.addWidget(QLabel("Date"))
        form_layout.addWidget(date_input)
        form_layout.addWidget(QLabel("Lieu"))
        form_layout.addWidget(lieu_input)
        form_layout.addWidget(QLabel("ID Auteur"))
        form_layout.addWidget(auteur_input)
        form_layout.addWidget(save_btn)

        def update_db():
            new_titre = titre_input.text()
            new_date = date_input.date().toString("yyyy-MM-dd")
            new_lieu = lieu_input.text()
            new_auteur = auteur_input.text()
            self.db.execute_query("""
                UPDATE competitions SET titre=%s, date=%s, lieu=%s, auteur_id=%s WHERE id=%s
            """, (new_titre, new_date, new_lieu, new_auteur, comp_id))
            self.load_competitions()
            dialog.accept()

        save_btn.clicked.connect(update_db)
        dialog.exec()

    def delete_competition_from_row(self, row):
        comp_id = int(self.competition_table.item(row, 0).text())
        reply = QMessageBox.question(self, "Confirmer",
                                   "Êtes-vous sûr de vouloir supprimer cette compétition ?",
                                   QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            try:
                self.db.execute_query("DELETE FROM competitions WHERE id = %s", (comp_id,))
                self.load_competitions()
                QMessageBox.information(self, "Succès", "Compétition supprimée.")
            except Exception as e:
                QMessageBox.critical(self, "Erreur", f"Impossible de supprimer la compétition.\n{str(e)}")

    def open_add_competition_dialog(self):
        from pages.add_competition_dialog import AddCompetitionDialog
        dialog = AddCompetitionDialog(self.db)
        if dialog.exec() == QDialog.Accepted:
            self.load_competitions()

    # === TAB DEMANDES DE PARTICIPATION ===
    def build_demandes_tab(self):
        layout = QVBoxLayout()
        self.demandes_table = QTableWidget()
        self.demandes_table.setColumnCount(5)
        self.demandes_table.setHorizontalHeaderLabels(["ID", "Membre", "Compétition", "Statut", "Actions"])
        layout.addWidget(self.demandes_table)
        return layout

    def load_demandes_participation(self):
        query = """
               SELECT dp.id, u.username, c.titre AS competition, dp.statut
               FROM demande_participation dp
               LEFT JOIN utilisateurs u ON dp.id_membre = u.id
               LEFT JOIN competitions c ON dp.id_competition = c.id
           """
        demandes = self.db.fetch_all(query)
        self.demandes_table.setRowCount(len(demandes) if demandes else 0)

        # Style du tableau
        self.demandes_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #444;
                gridline-color: #555;
                color: white;
                background-color: #2a2a2a;
                font-size: 14px;
            }
            QTableWidget::item {
                border: 1px solid #333;
                padding: 6px;
            }
            QHeaderView::section {
                background-color: #3a3a3a;
                padding: 6px;
                border: 1px solid #666;
                font-weight: bold;
            }
        """)

        for row, d in enumerate(demandes):
            demande_id, username, comp, statut = d
            self.demandes_table.setItem(row, 0, QTableWidgetItem(str(demande_id)))
            self.demandes_table.setItem(row, 1, QTableWidgetItem(username))
            self.demandes_table.setItem(row, 2, QTableWidgetItem(comp or ""))
            self.demandes_table.setItem(row, 3, QTableWidgetItem(statut or "en attente"))

            # Centrer le texte dans chaque cellule
            for i in range(4):  # Colonnes 0 à 3
                item = self.demandes_table.item(row, i)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

            # Colonne Actions
            action_layout = QHBoxLayout()
            accept_btn = QPushButton("Accepter")
            reject_btn = QPushButton("Refuser")
            accept_btn.setStyleSheet(self.button_style("green"))
            reject_btn.setStyleSheet(self.button_style("red"))
            accept_btn.clicked.connect(lambda _, r=row: self.handle_demande_statut(r, "acceptée"))
            reject_btn.clicked.connect(lambda _, r=row: self.handle_demande_statut(r, "refusée"))
            action_layout.addWidget(accept_btn)
            action_layout.addWidget(reject_btn)
            cell_widget = QWidget()
            cell_widget.setLayout(action_layout)
            self.demandes_table.setCellWidget(row, 4, cell_widget)

        self.demandes_table.setColumnWidth(4, 160)

        # Ajuster la hauteur des lignes
        for row in range(self.demandes_table.rowCount()):
            self.demandes_table.setRowHeight(row, 40)

    def handle_demande_statut(self, row, nouveau_statut):
        demande_id = int(self.demandes_table.item(row, 0).text())
        try:
            self.db.execute_query("UPDATE demande_participation SET statut = %s WHERE id = %s",
                                 (nouveau_statut, demande_id))
            self.load_demandes_participation()
        except Exception as e:
            QMessageBox.critical(self, "Erreur", f"Impossible de mettre à jour la demande.\n{str(e)}")

    # === GESTION DÉCONNEXION ===
    def handle_logout(self):
        from pages.login import LoginWindow
        self.close()
        self.login_window = LoginWindow(app=None)
        self.login_window.show()