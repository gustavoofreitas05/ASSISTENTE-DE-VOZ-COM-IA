"""
Módulo para gravação de áudio usando PyAudio
Permite gravar áudio enquanto a tecla ESPAÇO estiver pressionada
"""

import pyaudio
import wave
import keyboard


class AudioRecorder:
    """Classe para gravação de áudio em tempo real"""
    
    def __init__(self, filename="temp/gravacao.wav"):
        """
        Inicializa o gravador de áudio
        
        Args:
            filename (str): Caminho do arquivo onde o áudio será salvo
        """
        self.filename = filename
        self.chunk = 1024  # Tamanho do buffer
        self.sample_format = pyaudio.paInt16  # 16 bits por sample
        self.channels = 1  # Mono
        self.fs = 44100  # Taxa de amostragem (44.1kHz)
        
    def gravar_audio(self):
        """
        Grava áudio enquanto a tecla ESPAÇO estiver pressionada
        
        Returns:
            str: Caminho do arquivo de áudio gravado
        """
        p = pyaudio.PyAudio()
        
        print("\n" + "="*60)
        print("🎤 GRAVAÇÃO DE ÁUDIO")
        print("="*60)
        print("📍 Instruções:")
        print("   • Pressione e SEGURE a tecla ESPAÇO para começar a falar")
        print("   • Solte a tecla quando terminar de falar")
        print("="*60 + "\n")
        
        # Aguarda o usuário pressionar espaço
        print("⏸️  Aguardando... (pressione ESPAÇO)")
        keyboard.wait('space')
        
        print("🔴 GRAVANDO... (solte ESPAÇO para parar)")
        
        # Abre stream de áudio
        stream = p.open(
            format=self.sample_format,
            channels=self.channels,
            rate=self.fs,
            frames_per_buffer=self.chunk,
            input=True
        )
        
        frames = []
        
        # Grava enquanto espaço estiver pressionado
        while keyboard.is_pressed('space'):
            data = stream.read(self.chunk)
            frames.append(data)
        
        print("⏹️  Gravação finalizada!")
        
        # Para e fecha o stream
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        # Salva o arquivo WAV
        wf = wave.open(self.filename, 'wb')
        wf.setnchannels(self.channels)
        wf.setsampwidth(p.get_sample_size(self.sample_format))
        wf.setframerate(self.fs)
        wf.writeframes(b''.join(frames))
        wf.close()
        
        print(f"💾 Áudio salvo em: {self.filename}\n")
        
        return self.filename
