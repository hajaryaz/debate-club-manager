# core/auth.py
import hashlib
from core.database import Database

class AuthSystem:
    def __init__(self, db: Database):
        self.db = db

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_user(self, email, password, role):
        """Vérifie si un utilisateur existe avec cet email, rôle et mot de passe"""
        hashed_pw = self.hash_password(password)

        # 🔍 Affiche les données comparées
        print("🔍 Vérification utilisateur")
        print("Email saisi      :", email)
        print("Mot de passe saisi :", password)
        print("Hash du mot de passe :", hashed_pw)
        print("Rôle saisi       :", role)

        query = """
        SELECT id, username, role FROM utilisateurs 
        WHERE email = %s AND password = %s AND role = %s AND verified = TRUE
        """
        result = self.db.fetch_one(query, (email, hashed_pw, role))

        if result:
            print("✅ Utilisateur trouvé :", result)
        else:
            print("❌ Aucun utilisateur trouvé avec ces identifiants")

        return result