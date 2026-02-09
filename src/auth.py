# src/auth.py
import sqlite3
import hashlib

class AuthManager:
    def __init__(self, db_path="users.db"):
        self.db_path = db_path
        self._create_table()

    def _create_table(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    password TEXT NOT NULL
                )
            """)

    def _hash_password(self, password):
        return hashlib.md5(password.encode()).hexdigest()

    def create_user(self, username, password):
        try:
            with sqlite3.connect(self.db_path) as conn:
                conn.execute("INSERT INTO users VALUES (?, ?)", 
                             (username, self._hash_password(password)))
            return True
        except sqlite3.IntegrityError:
            return False  # Usuário já existe

    def login(self, username, password):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                                  (username, self._hash_password(password)))
            return cursor.fetchone() is not None