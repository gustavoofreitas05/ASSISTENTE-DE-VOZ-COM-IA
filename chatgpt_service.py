"""
Serviço de chat usando OpenAI ChatGPT
Mantém histórico da conversa e suporta múltiplos idiomas
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()


class ChatGPTService:
    """Classe para interação com a API ChatGPT da OpenAI"""
    
    def __init__(self, modelo="gpt-4o-mini"):
        """
        Inicializa o serviço do ChatGPT
        
        Args:
            modelo (str): Modelo a ser usado (gpt-4o-mini, gpt-4o, gpt-4-turbo, etc.)
        """
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key or api_key == 'sua_chave_api_aqui':
            raise ValueError(
                "❌ ERRO: Configure sua OPENAI_API_KEY no arquivo .env\n"
                "   Obtenha sua chave em: https://platform.openai.com/api-keys"
            )
        
        self.client = OpenAI(api_key=api_key)
        self.modelo = modelo
        self.historico = []
        
        print(f"🤖 ChatGPT inicializado (modelo: {modelo})\n")
    
    def enviar_mensagem(self, mensagem, idioma="português"):
        """
        Envia mensagem para o ChatGPT e retorna resposta
        
        Args:
            mensagem (str): Texto da pergunta/mensagem
            idioma (str): Idioma desejado para a resposta
        
        Returns:
            str: Resposta do ChatGPT
        """
        print(f"🤖 Processando com ChatGPT...")
        
        # Define mensagem de sistema com contexto de idioma
        if idioma.lower() != "inglês":
            system_message = (
                f"Você é um assistente prestativo e inteligente. "
                f"Responda sempre em {idioma}, de forma clara e concisa. "
                f"Mantenha suas respostas objetivas e úteis."
            )
        else:
            system_message = (
                "You are a helpful and intelligent assistant. "
                "Always respond clearly and concisely. "
                "Keep your answers objective and useful."
            )
        
        # Adiciona mensagem do usuário ao histórico
        self.historico.append({
            "role": "user",
            "content": mensagem
        })
        
        # Prepara mensagens para a API (sistema + histórico)
        mensagens = [
            {"role": "system", "content": system_message}
        ] + self.historico
        
        try:
            # Chama a API do ChatGPT
            resposta = self.client.chat.completions.create(
                model=self.modelo,
                messages=mensagens,
                temperature=0.7,
                max_tokens=500
            )
            
            resposta_texto = resposta.choices[0].message.content
            
            # Adiciona resposta do assistente ao histórico
            self.historico.append({
                "role": "assistant",
                "content": resposta_texto
            })
            
            print(f"💬 Resposta: '{resposta_texto}'\n")
            return resposta_texto
            
        except Exception as e:
            print(f"❌ Erro ao processar com ChatGPT: {e}\n")
            # Remove última mensagem do histórico em caso de erro
            if self.historico and self.historico[-1]["role"] == "user":
                self.historico.pop()
            raise
    
    def limpar_historico(self):
        """Limpa o histórico da conversa"""
        self.historico = []
        print("🗑️  Histórico da conversa limpo!\n")
    
    def obter_historico(self):
        """
        Retorna o histórico da conversa
        
        Returns:
            list: Lista de mensagens do histórico
        """
        return self.historico.copy()
    
    def contar_mensagens(self):
        """
        Retorna o número de mensagens no histórico
        
        Returns:
            int: Número de mensagens (usuário + assistente)
        """
        return len(self.historico)
