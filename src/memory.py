# src/memory.py
import sqlite3
import streamlit as st

class DeniseMemory:
    def __init__(self, username, db_path="users.db"):
        self.db_path = db_path
        self.username = username
        self._create_table()
        
        # Carregamos o histórico do banco de dados para a sessão do Streamlit
        if f"history_{self.username}" not in st.session_state:
            st.session_state[f"history_{self.username}"] = self._load_from_db()

    def _create_table(self):
        """Cria a tabela de mensagens se não existir."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    role TEXT,
                    content TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def _load_from_db(self):
        """Carrega apenas as mensagens do utilizador logado."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT role, content FROM messages WHERE username = ? ORDER BY timestamp ASC",
                (self.username,)
            )
            return [{"role": row[0], "content": row[1]} for row in cursor.fetchall()]

    def add(self, role, content):
        """Guarda a mensagem no banco de dados e na sessão."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT INTO messages (username, role, content) VALUES (?, ?, ?)",
                (self.username, role, content)
            )
        st.session_state[f"history_{self.username}"].append({"role": role, "content": content})

    def get_all(self):
        """Retorna o histórico da sessão atual."""
        return st.session_state[f"history_{self.username}"]

    def clear(self):
        """Apaga o histórico do utilizador no banco de dados."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM messages WHERE username = ?", (self.username,))
        st.session_state[f"history_{self.username}"] = []