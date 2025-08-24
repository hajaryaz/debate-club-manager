
import mysql.connector
from mysql.connector import Error
import hashlib

class Database:
    def __init__(self, config):
        self.config = config
        self.conn = None
        self.connect()

    def hash_password(self, password):
        """Hache un mot de passe avec SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()

    def connect(self):
        """Connexion à la base de données"""
        try:
            self.conn = mysql.connector.connect(**self.config)
            if self.conn.is_connected():
                print("✅ Connecté à la base")
        except Error as e:
            print(f"❌ Erreur de connexion : {e}")

    def fetch_one(self, query, params=None):
        cursor = self.conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.fetchone()

    def fetch_all(self, query, params=None):
        cursor = self.conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.fetchall()

    def execute_query(self, query, params=None):
        cursor = self.conn.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.conn.commit()
            return cursor
        except Error as e:
            print(f"❌ Erreur SQL : {e}")
            return None

    # --- Méthodes spécifiques ---
    def get_members(self):
        query = "SELECT id, username, email, section FROM utilisateurs WHERE role = 'membre'"
        return self.fetch_all(query)

    def is_present_today(self, member_id):
        from datetime import date
        today = date.today().strftime("%Y-%m-%d")
        query = "SELECT est_present FROM presence WHERE id_utilisateur = %s AND date = %s"
        result = self.fetch_one(query, (member_id, today))
        return bool(result and result[0]) if result else False

    def add_presence(self, member_id, day, present=True):
        query = """
        INSERT INTO presence (id_utilisateur, date, est_present)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE est_present = %s
        """
        self.execute_query(query, (member_id, day, present, present))
    def add_user(self, user_data):
        query = """
        INSERT INTO utilisateurs (username, email, password, role, phone, verified)
        VALUES (%s, %s, %s, %s, %s, TRUE)
        """
        self.execute_query(query, (
            user_data['username'],
            user_data['email'],
            user_data['password'],
            user_data.get('role', 'membre'),
            user_data.get('phone')
        ))