"""
Serviço de transcrição de áudio usando OpenAI Whisper
Suporta transcrição e tradução em múltiplos idiomas
"""

from openai import OpenAI
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()


class WhisperService:
    """Classe para interação com a API Whisper da OpenAI"""
    
    def __init__(self):
        """Inicializa o cliente OpenAI"""
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key or api_key == 'sua_chave_api_aqui':
            raise ValueError(
                "❌ ERRO: Configure sua OPENAI_API_KEY no arquivo .env\n"
                "   Obtenha sua chave em: https://platform.openai.com/api-keys"
            )
        self.client = OpenAI(api_key=api_key)
    
    def transcrever_audio(self, audio_path, idioma="pt"):
        """
        Transcreve áudio para texto usando Whisper
        
        Args:
            audio_path (str): Caminho do arquivo de áudio
            idioma (str): Código do idioma (pt, en, es, fr, de, it, etc.)
        
        Returns:
            str: Texto transcrito
        """
        print(f"🎧 Transcrevendo áudio (idioma: {idioma})...")
        
        try:
            with open(audio_path, "rb") as audio_file:
                transcricao = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language=idioma,
                    response_format="text"
                )
            
            texto = transcricao if isinstance(transcricao, str) else transcricao.text
            print(f"📝 Transcrição: '{texto}'\n")
            return texto
            
        except Exception as e:
            print(f"❌ Erro na transcrição: {e}\n")
            raise
    
    def traduzir_audio(self, audio_path):
        """
        Traduz áudio de qualquer idioma para inglês usando Whisper
        
        Args:
            audio_path (str): Caminho do arquivo de áudio
        
        Returns:
            str: Texto traduzido em inglês
        """
        print("🌍 Traduzindo áudio para inglês...")
        
        try:
            with open(audio_path, "rb") as audio_file:
                traducao = self.client.audio.translations.create(
                    model="whisper-1",
                    file=audio_file,
                    response_format="text"
                )
            
            texto = traducao if isinstance(traducao, str) else traducao.text
            print(f"📝 Tradução: '{texto}'\n")
            return texto
            
        except Exception as e:
            print(f"❌ Erro na tradução: {e}\n")
            raise
