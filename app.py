# app.py
import streamlit as st
from src.brain import DeniseBrain
from src.memory import DeniseMemory
from src.auth import AuthManager

st.set_page_config(page_title="Denise IA - Login", page_icon="🔐")

auth = AuthManager()

# --- Gerenciamento de Estado de Login ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user = None

def login_page():
    st.title("🔐 Acesso Denise_IA")
    
    tab1, tab2 = st.tabs(["Login", "Cadastrar"])
    
    with tab1:
        u = st.text_input("Usuário", key="login_user")
        p = st.text_input("Senha", type="password", key="login_pass")
        if st.button("Entrar"):
            if auth.login(u, p):
                st.session_state.logged_in = True
                st.session_state.user = u
                st.success(f"Bem-vindo, {u}!")
                st.rerun()
            else:
                st.error("Usuário ou senha incorretos.")

    with tab2:
        new_u = st.text_input("Novo Usuário", key="reg_user")
        new_p = st.text_input("Nova Senha", type="password", key="reg_pass")
        if st.button("Criar Conta"):
            if new_u and new_p:
                if auth.create_user(new_u, new_p):
                    st.success("Conta criada! Pode fazer login.")
                else:
                    st.error("Usuário já existe.")
            else:
                st.warning("Preencha todos os campos.")

# No seu app.py, dentro da função chat_page():

def chat_page():
    # Passamos o utilizador logado para a memória
    memory = DeniseMemory(username=st.session_state.user)
    brain = DeniseBrain()

    st.title(f"🤖 Denise_IA (Olá, {st.session_state.user})")

    # Mostrar histórico
    for msg in memory.get_all():
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Fale com a Denise..."):
        # Adicionar mensagem do utilizador
        memory.add("user", prompt)
        with st.chat_message("user"):
            st.markdown(prompt)

        # Resposta da Denise
        with st.chat_message("assistant"):
            with st.spinner("Denise a pensar..."):
                # Enviamos o histórico completo para o cérebro manter o contexto
                reply = brain.think(prompt, memory.get_all())
                st.markdown(reply)
        
        # Guardar resposta da Denise
        memory.add("assistant", reply)

# --- Lógica de Roteamento ---
if not st.session_state.logged_in:
    login_page()
else:
    chat_page()