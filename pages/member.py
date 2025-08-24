# member.py

from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QFrame,
    QPushButton, QLabel, QStackedWidget, QTableWidget, QTableWidgetItem, QMessageBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from core.database import Database
from datetime import date


class MemberDashboard(QWidget):
    def __init__(self, db: Database, user_id: int):
        super().__init__()
        self.db = db
        self.user_id = user_id

        # Layout principal
        main_layout = QHBoxLayout(self)

        # Barre de navigation latérale
        nav_bar = QFrame()
        nav_bar.setFixedWidth(160)
        nav_bar.setStyleSheet("background-color: #2a2a2a;")
        nav_layout = QVBoxLayout()

        # Logo centré
        self.logo = QLabel()
        self.logo.setPixmap(QPixmap("logo.jpg").scaledToHeight(60))
        self.logo.setAlignment(Qt.AlignCenter)
        nav_layout.addWidget(self.logo)

        title = QLabel("<h3>Espace Membre</h3>")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 14px; font-weight: bold;")
        nav_layout.addWidget(title)

        # Boutons de navigation
        self.btn_competitions = QPushButton("Compétitions")
        self.btn_events = QPushButton("Événements")

        for btn in [self.btn_competitions, self.btn_events]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: white;
                    padding: 10px;
                    text-align: left;
                    border: none;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #3a3a3a;
                }
            """)
            nav_layout.addWidget(btn)

        self.btn_logout = QPushButton("Déconnexion")
        self.btn_logout.setStyleSheet("""
            QPushButton {
                background-color: #d32f2f;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
                margin-top: auto;
            }
            QPushButton:hover {
                background-color: #b71c1c;
            }
        """)
        nav_layout.addWidget(self.btn_logout)

        nav_bar.setLayout(nav_layout)
        main_layout.addWidget(nav_bar)

        # Zone de contenu central
        self.content_area = QStackedWidget()

        # Onglet Compétitions
        self.competitions_tab = self.build_competitions_tab()
        self.content_area.addWidget(self.competitions_tab)

        # Onglet Événements
        self.events_tab = self.build_events_tab()
        self.content_area.addWidget(self.events_tab)

        main_layout.addWidget(self.content_area, 1)

        # Connexions des boutons
        self.btn_competitions.clicked.connect(lambda: self.content_area.setCurrentIndex(0))
        self.btn_events.clicked.connect(lambda: self.content_area.setCurrentIndex(1))
        self.btn_logout.clicked.connect(self.handle_logout)

        # Charger les données initiales
        self.load_competitions()
        self.load_events()

        # Appliquer style global foncé
        self.setStyleSheet("""
            background-color: #1e1e1e;
            color: white;
            font-family: Arial, sans-serif;
        """)

    def build_competitions_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Titre
        title = QLabel("Compétitions à venir")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Tableau compétitions avec colonne "Statut"
        self.competitions_table = QTableWidget()
        self.competitions_table.setColumnCount(5)  # ID, Titre, Date, Statut, Actions
        self.competitions_table.setHorizontalHeaderLabels(["ID", "Titre", "Date", "Statut", "Actions"])
        layout.addWidget(self.competitions_table)

        return tab

    def build_events_tab(self):
        tab = QWidget()
        layout = QVBoxLayout(tab)

        # Titre
        title = QLabel("Événements publiés")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Tableau événements
        self.events_table = QTableWidget()
        self.events_table.setColumnCount(3)
        self.events_table.setHorizontalHeaderLabels(["ID", "Titre", "Date"])
        layout.addWidget(self.events_table)

        return tab

    def load_competitions(self):
        query = "SELECT id, titre, date, lieu FROM competitions WHERE date >= CURDATE()"
        competitions = self.db.fetch_all(query)

        if not competitions:
            self.competitions_table.setRowCount(0)
            return

        self.competitions_table.setRowCount(len(competitions))

        for row, comp in enumerate(competitions):
            comp_id, title, date_obj, location = comp
            date_str = date_obj.strftime("%Y-%m-%d") if isinstance(date_obj, date) else str(date_obj)

            self.competitions_table.setItem(row, 0, QTableWidgetItem(str(comp_id)))
            self.competitions_table.setItem(row, 1, QTableWidgetItem(title))
            self.competitions_table.setItem(row, 2, QTableWidgetItem(date_str))

            # Afficher le statut de la demande
            statut = self.get_participation_status(self.user_id, comp_id)
            statut_item = QTableWidgetItem(statut or "non envoyée")
            statut_item.setTextAlignment(Qt.AlignCenter)
            self.competitions_table.setItem(row, 3, statut_item)

            # Colonne Actions
            participate_btn = QPushButton("Demander à participer")
            participate_btn.setStyleSheet("""
                QPushButton {
                    background-color: #388e3c;
                    color: white;
                    padding: 8px;
                    border-radius: 5px;
                    font-weight: bold;
                    min-width: 160px;
                    text-align: center;
                }
                QPushButton:hover {
                    background-color: #2e7d32;
                }
            """)
            participate_btn.clicked.connect(lambda _, cid=comp_id: self.request_participation(cid))
            self.competitions_table.setCellWidget(row, 4, participate_btn)

            # Centrer autres cellules
            for i in range(3):  # ID, Titre, Date
                item = self.competitions_table.item(row, i)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

        # Appliquer style au tableau
        self.apply_table_style(self.competitions_table)
        self.competitions_table.setColumnWidth(4, 180)  # Largeur du bouton

    def get_participation_status(self, user_id, competition_id):
        """Récupère le statut de la demande de participation"""
        query = """
        SELECT statut FROM demande_participation 
        WHERE id_membre = %s AND id_competition = %s
        """
        result = self.db.fetch_one(query, (user_id, competition_id))
        return result[0] if result else None

    def request_participation(self, competition_id):
        check_query = """
        SELECT * FROM demande_participation 
        WHERE id_membre = %s AND id_competition = %s
        """
        result = self.db.fetch_one(check_query, (self.user_id, competition_id))

        if result:
            QMessageBox.information(self, "Info", "Demande déjà envoyée.")
            return

        insert_query = """
        INSERT INTO demande_participation (id_membre, id_competition, statut)
        VALUES (%s, %s, 'en_attente')
        """
        self.db.execute_query(insert_query, (self.user_id, competition_id))
        QMessageBox.information(self, "Succès", "Votre demande a été envoyée à l'admin.")

        # Rafraîchir l'affichage du statut
        self.load_competitions()

    def apply_table_style(self, table: QTableWidget):
        table.setStyleSheet("""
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

    def load_events(self):
        query = "SELECT id, titre, date FROM events ORDER BY date DESC"
        events = self.db.fetch_all(query)

        if not events:
            self.events_table.setRowCount(0)
            return

        self.events_table.setRowCount(len(events))

        for row, event in enumerate(events):
            event_id, title, date_event = event
            date_str = date_event.strftime("%Y-%m-%d") if isinstance(date_event, date) else str(date_event)

            self.events_table.setItem(row, 0, QTableWidgetItem(str(event_id)))
            self.events_table.setItem(row, 1, QTableWidgetItem(title))
            self.events_table.setItem(row, 2, QTableWidgetItem(date_str))

            for i in range(3):
                item = self.events_table.item(row, i)
                if item:
                    item.setTextAlignment(Qt.AlignCenter)

        self.apply_table_style(self.events_table)

    def handle_logout(self):
        from pages.login import LoginWindow
        self.close()
        self.login_window = LoginWindow(app=None)
        self.login_window.show()