"""
Assistente de Voz com IA
Combina Whisper (Speech-to-Text), ChatGPT e gTTS (Text-to-Speech)
para criar conversas multi-idiomas por voz
"""

import os
from audio_recorder import AudioRecorder
from whisper_service import WhisperService
from chatgpt_service import ChatGPTService
from tts_service import TTSService


class AssistenteVoz:
    """Classe principal do assistente de voz com IA"""
    
    def __init__(self):
        """Inicializa o assistente e todos os serviços"""
        # Cria pasta temp se não existir
        os.makedirs("temp", exist_ok=True)
        
        print("\n" + "="*70)
        print(" "*20 + "🎙️  ASSISTENTE DE VOZ COM IA")
        print("="*70)
        print("Tecnologias: Whisper + ChatGPT + Google TTS")
        print("="*70 + "\n")
        
        # Inicializa serviços
        try:
            print("🔧 Inicializando serviços...\n")
            self.recorder = AudioRecorder()
            self.whisper = WhisperService()
            self.chatgpt = ChatGPTService()
            self.tts = TTSService()
            print("✅ Todos os serviços inicializados com sucesso!\n")
            
        except Exception as e:
            print(f"\n❌ Erro ao inicializar serviços: {e}")
            print("   Verifique se a OPENAI_API_KEY está configurada no .env\n")
            raise
        
        # Configurações de idioma padrão
        self.idioma_entrada = "pt"  # Português
        self.idioma_saida = "pt"    # Português
    
    def configurar_idiomas(self):
        """Permite ao usuário configurar os idiomas de entrada e saída"""
        print("\n" + "="*70)
        print("⚙️  CONFIGURAÇÃO DE IDIOMAS")
        print("="*70)
        print("\n📋 Idiomas suportados:")
        print("   pt - Português      en - Inglês       es - Espanhol")
        print("   fr - Francês        de - Alemão       it - Italiano")
        print("   ja - Japonês        ko - Coreano      zh - Chinês")
        print("   ru - Russo          ar - Árabe        hi - Hindi")
        print("   E muitos outros...\n")
        
        print("🎤 Idioma de ENTRADA (o idioma que você vai falar):")
        entrada = input(f"   Digite o código (atual: {self.idioma_entrada}): ").strip().lower()
        if entrada:
            self.idioma_entrada = entrada
        
        print("\n🔊 Idioma de SAÍDA (o idioma da resposta):")
        saida = input(f"   Digite o código (atual: {self.idioma_saida}): ").strip().lower()
        if saida:
            self.idioma_saida = saida
        
        print(f"\n✅ Configurado: Você fala em '{self.idioma_entrada}' → Recebe em '{self.idioma_saida}'")
        print("="*70 + "\n")
    
    def executar_conversa(self):
        """Executa um ciclo completo de conversa"""
        try:
            # ETAPA 1: Gravar áudio
            arquivo_audio = self.recorder.gravar_audio()
            
            # ETAPA 2: Transcrever com Whisper
            print("-"*70)
            texto_transcrito = self.whisper.transcrever_audio(
                arquivo_audio,
                idioma=self.idioma_entrada
            )
            
            # ETAPA 3: Processar com ChatGPT
            print("-"*70)
            nome_idioma = self._obter_nome_idioma(self.idioma_saida)
            resposta = self.chatgpt.enviar_mensagem(
                texto_transcrito,
                idioma=nome_idioma
            )
            
            # ETAPA 4: Converter resposta para fala
            print("-"*70)
            arquivo_resposta = self.tts.texto_para_fala(
                resposta,
                idioma=self.idioma_saida
            )
            
            # ETAPA 5: Reproduzir áudio
            self.tts.reproduzir_audio(arquivo_resposta)
            
            print("="*70)
            print("✅ Conversa concluída com sucesso!")
            print("="*70 + "\n")
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Operação cancelada pelo usuário.\n")
        except Exception as e:
            print(f"\n❌ Erro durante a conversa: {e}\n")
    
    def _obter_nome_idioma(self, codigo):
        """
        Converte código de idioma para nome em português
        
        Args:
            codigo (str): Código do idioma (pt, en, es, etc.)
        
        Returns:
            str: Nome do idioma em português
        """
        idiomas = {
            "pt": "português",
            "en": "inglês",
            "es": "espanhol",
            "fr": "francês",
            "de": "alemão",
            "it": "italiano",
            "ja": "japonês",
            "ko": "coreano",
            "zh": "chinês",
            "ru": "russo",
            "ar": "árabe",
            "hi": "hindi",
            "nl": "holandês",
            "sv": "sueco",
            "no": "norueguês",
            "da": "dinamarquês",
            "fi": "finlandês",
            "pl": "polonês",
            "tr": "turco",
            "vi": "vietnamita",
            "th": "tailandês"
        }
        return idiomas.get(codigo.lower(), "português")
    
    def mostrar_menu(self):
        """Exibe o menu de opções"""
        print("\n" + "="*70)
        print("📋 MENU DE OPÇÕES")
        print("="*70)
        print("1. 🎤 Nova conversa")
        print("2. 🌍 Alterar idiomas")
        print("3. 📊 Ver estatísticas")
        print("4. 🗑️  Limpar histórico")
        print("5. ❌ Sair")
        print("="*70)
    
    def mostrar_estatisticas(self):
        """Mostra estatísticas da conversa atual"""
        num_mensagens = self.chatgpt.contar_mensagens()
        print("\n" + "="*70)
        print("📊 ESTATÍSTICAS DA CONVERSA")
        print("="*70)
        print(f"💬 Mensagens trocadas: {num_mensagens}")
        print(f"🎤 Idioma de entrada: {self.idioma_entrada}")
        print(f"🔊 Idioma de saída: {self.idioma_saida}")
        print("="*70 + "\n")
    
    def executar(self):
        """Loop principal do assistente"""
        while True:
            self.mostrar_menu()
            
            opcao = input("\n👉 Escolha uma opção (1-5): ").strip()
            
            if opcao == "1":
                # Nova conversa
                self.executar_conversa()
                
            elif opcao == "2":
                # Alterar idiomas
                self.configurar_idiomas()
                
            elif opcao == "3":
                # Ver estatísticas
                self.mostrar_estatisticas()
                
            elif opcao == "4":
                # Limpar histórico
                self.chatgpt.limpar_historico()
                
            elif opcao == "5":
                # Sair
                print("\n" + "="*70)
                print("👋 Obrigado por usar o Assistente de Voz com IA!")
                print("="*70 + "\n")
                break
                
            else:
                print("\n❌ Opção inválida! Escolha entre 1 e 5.\n")


def main():
    """Função principal"""
    try:
        assistente = AssistenteVoz()
        assistente.executar()
    except KeyboardInterrupt:
        print("\n\n👋 Programa encerrado pelo usuário. Até logo!\n")
    except Exception as e:
        print(f"\n❌ Erro fatal: {e}\n")


if __name__ == "__main__":
    main()
