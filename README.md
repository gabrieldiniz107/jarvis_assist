# J.A.R.V.I.S. v1.0

> Just A Rather Very Intelligent System

Assistente pessoal para macOS que ativa o workspace ao detectar **duas palmas** no microfone. Ao ativar, em paralelo:

- Cumprimenta com voz sintetizada (ElevenLabs) informando horário e clima de Brasília.
- Abre Spotify (tocando a faixa configurada), VS Code no projeto configurado e o navegador na URL configurada.
- Posiciona cada app em tela cheia.

## Estrutura

```
jarvis1.0/
├── main.py                  # entry point
├── jarvis/                  # pacote
│   ├── __init__.py
│   ├── config.py            # configurações (lê do .env)
│   ├── clap_detector.py     # detecção de palmas via microfone
│   ├── greeting.py          # saudação + clima + TTS ElevenLabs
│   └── workspace.py         # abre Spotify / VS Code / browser
├── requirements.txt
├── .env.example
└── .gitignore
```

## Pré-requisitos

- macOS (usa AppleScript / `osascript` para tela cheia).
- Python 3.9+ (usa `zoneinfo` da stdlib).
- Microfone habilitado para o terminal (System Settings → Privacy & Security → Microphone).
- Conta ElevenLabs com API key.
- VS Code com o comando `code` no PATH (Command Palette → "Shell Command: Install 'code' command").

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# edite .env e coloque sua ELEVENLABS_API_KEY
```

## Configuração

Edite `jarvis/config.py` para ajustar:

- `ELEVENLABS_VOICE_ID` — voz do TTS.
- `CITY` / `TIMEZONE` — cidade e fuso para clima/saudação.
- `SPOTIFY_URI` — faixa que toca na ativação.
- `VSCODE_PATH` — projeto que abre no VS Code.
- `BROWSER_URL` — URL aberta no navegador.
- `CLAP_THRESHOLD`, `CLAP_MIN_INTERVAL`, `CLAP_MAX_INTERVAL` — sensibilidade da detecção.

## Uso

```bash
source venv/bin/activate
python main.py
```

Bata duas palmas para ativar. `Ctrl+C` para encerrar.

## Notas

- O clima é obtido via [wttr.in](https://wttr.in) (sem API key).
- O `.env` está no `.gitignore` — nunca faça commit da sua API key.
