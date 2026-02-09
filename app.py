# app.py
import streamlit as st
from src.brain import DeniseBrain
from src.memory import DeniseMemory

# Configuração da Página
st.set_page_config(page_title="Denise IA", page_icon="🧠", layout="centered")
st.title("💬 Denise - Assistente Local")

# Inicialização dos Módulos
brain = DeniseBrain(model="mistral") # Certifique-se de ter o mistral no ollama
memory = DeniseMemory()

# Sidebar
with st.sidebar:
    st.header("Configurações")
    if st.button("Esquecer Conversa"):
        memory.clear()
        st.rerun()
    st.info("Rodando localmente via Ollama")

# Renderizar Chat
for msg in memory.get_all():
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input do Usuário
if prompt := st.chat_input("Fale com a Denise..."):
    # 1. Usuário fala
    memory.add("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Denise pensa
    with st.chat_message("assistant"):
        with st.spinner("Denise está pensando..."):
            context = memory.get_context()
            reply = brain.think(prompt, context)
            st.markdown(reply)
    
    # 3. Denise guarda na memória
    memory.add("assistant", reply)