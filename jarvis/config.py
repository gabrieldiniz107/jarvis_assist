import os
from dotenv import load_dotenv

load_dotenv()

# ElevenLabs
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")
ELEVENLABS_VOICE_ID = "pNInz6obpgDQGcFmaJgB"  # "Adam" - voz masculina

# Localização e Timezone
CITY = "Brasilia"
TIMEZONE = "America/Sao_Paulo"

# Spotify - "Should I Stay or Should I Go"
SPOTIFY_URI = "spotify:track:39shmbIHICJ2Wxnk1fPSdz"

# VS Code workspace
VSCODE_PATH = "/Users/gabrieldiniz/Development/cria/criaconnect"

# Browser
BROWSER_URL = "https://www.b3.com.br/pt_br/para-voce"

# Clap detection
CLAP_THRESHOLD = 0.6       # Amplitude mínima para considerar uma palma (0-1)
CLAP_MIN_INTERVAL = 0.15   # Intervalo mínimo entre palmas (segundos)
CLAP_MAX_INTERVAL = 0.8    # Intervalo máximo entre palmas (segundos)
SAMPLE_RATE = 44100         # Taxa de amostragem do microfone
BLOCK_SIZE = 1024           # Tamanho do bloco de áudio
