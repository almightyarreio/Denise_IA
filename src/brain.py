import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

class DeniseBrain:
    def __init__(self, model=None, api_url=None):
        # 1. Configuração do Modelo
        self.model = model or os.getenv("MODEL_NAME", "tinyllama")
        
        # 2. Configuração da URL (Limpeza automática para evitar 404)
        raw_url = api_url or os.getenv("OLLAMA_URL", "http://localhost:11434")
        base_url = raw_url.replace("/api/generate", "").replace("/api/chat", "").rstrip("/")
        self.api_url = f"{base_url}/api/chat"
        
        # 3. Definição da Personalidade (O que estava faltando!)
        self.system_message = {
            "role": "system", 
            "content": (
                "Você é a Denise, uma IA assistente da Recôncavo NET. "
                "Você adora Python, Debian e resolver problemas de rede. "
                "Responda sempre de forma curta, direta e em Português do Brasil."
            )
        }

    def think(self, prompt, history=[]):
        """
        Envia a conversa estruturada para o Ollama.
        """
        # Monta a lista de mensagens no formato que o TinyLlama entende
        # [System] + [Histórico] + [Pergunta Atual]
        messages = [self.system_message] + history + [{"role": "user", "content": prompt}]

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": 0.5, # Menor temperatura = menos chances de inventar coisas
            }
        }
        
        try:
            print(f"🔗 Chamando API: {self.api_url} | Modelo: {self.model}")
            r = requests.post(self.api_url, json=payload)
            
            if r.status_code == 200:
                return r.json()["message"]["content"]
            else:
                return f"Erro na API ({r.status_code}): {r.text}"
        except Exception as e:
            return f"Erro de conexão: {e}"