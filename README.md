# 🎙️ Assistente de Voz com IA Multi-Idiomas

Sistema completo de conversação por voz que integra **Whisper** (Speech-to-Text), **ChatGPT** (Processamento de Linguagem Natural) e **Google TTS** (Text-to-Speech) para criar uma experiência de conversa inteligente e multilíngue.

## 🌟 Características

- ✅ **Conversação por voz** em mais de 90 idiomas
- ✅ **Transcrição precisa** com Whisper da OpenAI
- ✅ **Respostas inteligentes** com ChatGPT
- ✅ **Síntese de voz** com Google Text-to-Speech
- ✅ **Multi-idiomas**: fale em um idioma, receba em outro
- ✅ **Histórico de conversa** mantido em memória
- ✅ **Interface simples** via linha de comando

## 🚀 Tecnologias Utilizadas

| Tecnologia | Função |
|------------|--------|
| **Whisper (OpenAI)** | Reconhecimento de fala (ASR) com suporte a 90+ idiomas |
| **ChatGPT (OpenAI)** | Processamento de linguagem natural e geração de respostas |
| **Google TTS** | Síntese de voz em múltiplos idiomas |
| **PyAudio** | Gravação de áudio em tempo real |

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Chave de API da OpenAI ([obtenha aqui](https://platform.openai.com/api-keys))
- Microfone funcional

## 🔧 Instalação

### 1. Clone ou baixe o projeto

```bash
git clone seu-repositorio
cd chat-voz-ia
```

### 2. Crie um ambiente virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

**Nota para Windows**: Se o PyAudio der erro, use:
```bash
pip install pipwin
pipwin install pyaudio
```

### 4. Configure a API Key

Crie um arquivo `.env` na raiz do projeto:

```env
OPENAI_API_KEY=sua_chave_api_aqui
```

## 🎮 Como Usar

### Executar o programa

```bash
python main.py
```

### Fluxo de uso

1. **Configurar idiomas** (opcional)
   - Escolha o idioma de entrada (que você vai falar)
   - Escolha o idioma de saída (que receberá a resposta)

2. **Iniciar conversa**
   - Pressione e **SEGURE** a tecla ESPAÇO
   - Fale sua pergunta
   - Solte ESPAÇO quando terminar

3. **Aguardar resposta**
   - O sistema transcreve sua fala
   - O ChatGPT processa e gera uma resposta
   - A resposta é convertida em áudio e reproduzida

## 🌍 Idiomas Suportados

### Principais idiomas:

| Código | Idioma | Código | Idioma |
|--------|--------|--------|--------|
| `pt` | Português | `en` | Inglês |
| `es` | Espanhol | `fr` | Francês |
| `de` | Alemão | `it` | Italiano |
| `ja` | Japonês | `ko` | Coreano |
| `zh` | Chinês | `ru` | Russo |
| `ar` | Árabe | `hi` | Hindi |

E mais de 80 outros idiomas!

## 📁 Estrutura do Projeto

```
chat-voz-ia/
│
├── .env                    # Configurações (API Key)
├── main.py                 # Aplicação principal
├── audio_recorder.py       # Gravação de áudio
├── whisper_service.py      # Serviço Whisper (STT)
├── chatgpt_service.py      # Serviço ChatGPT
├── tts_service.py          # Serviço TTS
├── requirements.txt        # Dependências
├── README.md              # Documentação
│
└── temp/                  # Arquivos temporários
    ├── gravacao.wav       # Áudio gravado
    └── resposta.mp3       # Resposta em áudio
```

## 🎯 Exemplos de Uso

### Exemplo 1: Conversa em português
```
Entrada (voz): "Qual é a capital da França?"
Saída (voz): "A capital da França é Paris."
```

### Exemplo 2: Multi-idiomas
```
Configuração: PT → EN (fala português, recebe inglês)
Entrada (voz PT): "Como está o tempo hoje?"
Saída (voz EN): "I don't have access to real-time weather data..."
```

### Exemplo 3: Tradução simultânea
```
Configuração: EN → ES (fala inglês, recebe espanhol)
Entrada (voz EN): "What are the best restaurants in Madrid?"
Saída (voz ES): "Los mejores restaurantes en Madrid incluyen..."
```

## ⚙️ Configurações Avançadas

### Alterar modelo do ChatGPT

No arquivo `main.py`, modifique:

```python
self.chatgpt = ChatGPTService(modelo="gpt-4")  # ou gpt-4-turbo, gpt-3.5-turbo
```

### Ajustar qualidade do áudio

No arquivo `audio_recorder.py`:

```python
self.fs = 48000  # Aumentar taxa de amostragem (padrão: 44100)
```

## 🐛 Solução de Problemas

### Erro: "OPENAI_API_KEY não configurada"
- Verifique se o arquivo `.env` existe
- Confirme que a chave está correta
- Reinicie o terminal após criar o `.env`

### Erro: PyAudio não instala (Windows)
```bash
pip install pipwin
pipwin install pyaudio
```

### Áudio não reproduz (Linux)
```bash
sudo apt-get install mpg123
```

### Microfone não funciona
- Verifique permissões do microfone
- Teste com outro aplicativo
- No Windows, vá em: Configurações > Privacidade > Microfone

## 💡 Melhorias Futuras

- [ ] Interface gráfica (GUI)
- [ ] Detecção automática de idioma
- [ ] Salvamento de histórico em arquivo
- [ ] Suporte a múltiplas vozes
- [ ] Wake word ("Ok, Assistente")
- [ ] Integração com dispositivos IoT
- [ ] Modo de tradução em tempo real

## 📊 Custos da API OpenAI

- **Whisper**: ~$0.006 por minuto de áudio
- **ChatGPT (GPT-4o-mini)**: ~$0.15 por 1M tokens de entrada
- **ChatGPT (GPT-4)**: ~$5.00 por 1M tokens de entrada

Consulte os [preços atualizados da OpenAI](https://openai.com/pricing).

## 📄 Licença

Este projeto é de código aberto para fins educacionais.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📧 Suporte

Para dúvidas ou problemas:
1. Verifique a documentação acima
2. Consulte os issues no repositório
3. Abra um novo issue se necessário

---

**Desenvolvido com ❤️ usando tecnologias de IA de ponta**
