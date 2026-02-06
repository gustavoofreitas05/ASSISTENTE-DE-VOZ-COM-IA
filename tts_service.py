"""
Serviço de Text-to-Speech (TTS) usando Google TTS
Converte texto em áudio e reproduz
"""

from gtts import gTTS
import os
import platform
import subprocess


class TTSService:
    """Classe para conversão de texto em fala"""
    
    def __init__(self):
        """Inicializa o serviço TTS"""
        self.sistema = platform.system()
        print(f"🔊 Serviço TTS inicializado (SO: {self.sistema})\n")
    
    def texto_para_fala(self, texto, idioma="pt", arquivo_saida="temp/resposta.mp3"):
        """
        Converte texto em áudio usando Google TTS
        
        Args:
            texto (str): Texto para converter em fala
            idioma (str): Código do idioma (pt, en, es, fr, de, it, etc.)
            arquivo_saida (str): Caminho do arquivo de áudio de saída
        
        Returns:
            str: Caminho do arquivo de áudio gerado
        """
        print(f"🔊 Gerando áudio em {idioma}...")
        
        try:
            # Cria objeto gTTS
            tts = gTTS(text=texto, lang=idioma, slow=False)
            
            # Salva o arquivo de áudio
            tts.save(arquivo_saida)
            
            print(f"✅ Áudio gerado: {arquivo_saida}\n")
            return arquivo_saida
            
        except Exception as e:
            print(f"❌ Erro ao gerar áudio: {e}\n")
            raise
    
    def reproduzir_audio(self, arquivo_audio):
        """
        Reproduz o arquivo de áudio
        
        Args:
            arquivo_audio (str): Caminho do arquivo de áudio
        """
        print(f"▶️  Reproduzindo áudio...\n")
        
        try:
            if self.sistema == "Windows":
                # Windows: usa o reprodutor padrão
                os.startfile(arquivo_audio)
                
            elif self.sistema == "Darwin":  # macOS
                # macOS: usa afplay
                subprocess.run(['afplay', arquivo_audio], check=True)
                
            else:  # Linux
                # Linux: tenta diferentes players
                players = ['mpg123', 'ffplay', 'cvlc', 'mplayer']
                for player in players:
                    try:
                        subprocess.run([player, arquivo_audio], 
                                     check=True, 
                                     stdout=subprocess.DEVNULL, 
                                     stderr=subprocess.DEVNULL)
                        break
                    except (subprocess.CalledProcessError, FileNotFoundError):
                        continue
                else:
                    print("⚠️  Nenhum player de áudio encontrado no Linux.")
                    print(f"   Instale um: sudo apt-get install mpg123")
                    print(f"   Ou abra manualmente: {arquivo_audio}\n")
                    
        except Exception as e:
            print(f"❌ Erro ao reproduzir áudio: {e}")
            print(f"   Tente abrir manualmente: {arquivo_audio}\n")
    
    def texto_para_fala_e_reproduzir(self, texto, idioma="pt"):
        """
        Converte texto em fala e reproduz imediatamente
        
        Args:
            texto (str): Texto para converter
            idioma (str): Código do idioma
        
        Returns:
            str: Caminho do arquivo gerado
        """
        arquivo = self.texto_para_fala(texto, idioma)
        self.reproduzir_audio(arquivo)
        return arquivo
