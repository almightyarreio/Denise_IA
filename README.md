# Denise_IA 🤖

Uma assistente pessoal modular rodando localmente com **Ollama** e **Streamlit**.

## ✨ Funcionalidades
- **Autenticação Local:** Login e cadastro com senhas em MD5 via SQLite.
- **Memória Persistente:** Histórico de chat isolado por usuário no banco de dados.
- **Cérebro Modular:** Integração com modelos locais (TinyLlama/Mistral).
- **Interface Web:** Desenvolvida em Streamlit para fácil uso.

## 🚀 Como Rodar
1. Instale as dependências: `pip install -r requirements.txt`
2. Certifique-se que o Ollama está rodando e faça o pull: `ollama pull tinyllama`
3. Execute o app: `streamlit run app.py`