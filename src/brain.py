# src/brain.py
import requests

class DeniseBrain:
    def __init__(self, model="mistral", api_url="http://localhost:11434/api/generate"):
        self.model = model
        self.api_url = api_url

    def think(self, prompt, context=""):
        """Envia o prompt + contexto para o modelo local."""
        full_input = f"Contexto: {context}\n\nUsuário: {prompt}" if context else prompt
        
        payload = {
            "model": self.model,
            "prompt": full_input,
            "stream": False
        }
        
        try:
            r = requests.post(self.api_url, json=payload)
            if r.status_code == 200:
                return r.json().get("response", "...")
            return f"Erro: {r.status_code}"
        except Exception as e:
            return f"Erro de conexão com Denise: {e}"