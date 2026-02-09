# src/llm_engine.py
import requests
import json

class LocalLLMAgent:
    def __init__(self, model_name="llama3", api_url="http://localhost:11434/api/generate"):
        self.model_name = model_name
        self.api_url = api_url

    def generate_response(self, prompt, context=None):
        """
        Gera uma resposta usando a API local (ex: Ollama).
        Aceita um histórico/contexto se necessário.
        """
        full_prompt = prompt
        
        # Se houver contexto (histórico), concatenamos de forma simples
        # Em implementações futuras, usaremos LangChain para gerir isso melhor.
        if context:
            full_prompt = f"Contexto anterior:\n{context}\n\nUsuário: {prompt}"

        payload = {
            "model": self.model_name,
            "prompt": full_prompt,
            "stream": False  # Para simplificar o MVP, sem stream por enquanto
        }

        try:
            response = requests.post(self.api_url, json=payload)
            response.raise_for_status()
            return response.json().get("response", "Erro: Resposta vazia do modelo.")
        except requests.exceptions.RequestException as e:
            return f"Erro de conexão com o modelo local: {e}"

# Teste rápido se rodar o arquivo direto
if __name__ == "__main__":
    agent = LocalLLMAgent()
    print(agent.generate_response("Olá, quem é você?"))