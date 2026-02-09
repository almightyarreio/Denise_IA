# src/memory.py
import streamlit as st

class DeniseMemory:
    def __init__(self):
        # Se não existir histórico na sessão, cria um vazio
        if "history" not in st.session_state:
            st.session_state.history = []

    def add(self, role, content):
        st.session_state.history.append({"role": role, "content": content})

    def get_all(self):
        return st.session_state.history

    def get_context(self, limit=5):
        """Retorna as últimas mensagens formatadas para ajudar o cérebro."""
        recent = st.session_state.history[-limit:]
        return "\n".join([f"{m['role']}: {m['content']}" for m in recent])
    
    def clear(self):
        st.session_state.history = []