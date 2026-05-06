import io
import datetime
import requests
import pygame
from zoneinfo import ZoneInfo
from .config import ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID, CITY, TIMEZONE


def _get_greeting() -> str:
    """Retorna saudação baseada no horário de Brasília."""
    now = datetime.datetime.now(ZoneInfo(TIMEZONE))
    hour = now.hour
    if 6 <= hour < 12:
        return "Bom dia"
    elif 12 <= hour < 18:
        return "Boa tarde"
    else:
        return "Boa noite"


def _get_time_text() -> str:
    """Retorna o horário atual formatado."""
    now = datetime.datetime.now(ZoneInfo(TIMEZONE))
    hour = now.hour
    minute = now.minute

    if minute == 0:
        time_str = f"{hour} horas"
    else:
        time_str = f"{hour} e {minute}"

    if 0 <= hour < 12:
        period = "da manhã"
    elif 12 <= hour < 18:
        period = "da tarde"
    else:
        period = "da noite"

    return f"São {time_str} {period}, horário de Brasília"


def _get_weather() -> str:
    """Busca clima atual via wttr.in (gratuito, sem API key)."""
    try:
        resp = requests.get(
            f"https://wttr.in/{CITY}?format=j1",
            timeout=5,
            headers={"Accept-Language": "pt-BR"},
        )
        resp.raise_for_status()
        data = resp.json()
        current = data["current_condition"][0]
        temp = current["temp_C"]
        # Descrição em português
        desc_pt = current.get("lang_pt", [{}])
        if desc_pt:
            desc = desc_pt[0].get("value", current["weatherDesc"][0]["value"])
        else:
            desc = current["weatherDesc"][0]["value"]
        return f"Temperatura atual em Brasília: {temp} graus, {desc.lower()}"
    except Exception:
        return "Não foi possível obter o clima no momento"


def _build_greeting_text() -> str:
    """Monta o texto completo da saudação."""
    greeting = _get_greeting()
    time_text = _get_time_text()
    weather = _get_weather()
    return f"{greeting}, senhor. {time_text}. {weather}. O que temos pra hoje?"


def _speak_elevenlabs(text: str) -> None:
    """Sintetiza e reproduz voz usando ElevenLabs API."""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}"
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json",
    }
    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75,
        },
    }

    resp = requests.post(url, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()

    # Reproduz o áudio
    pygame.mixer.init()
    audio_data = io.BytesIO(resp.content)
    pygame.mixer.music.load(audio_data)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    pygame.mixer.quit()


def greet() -> None:
    """Executa a saudação completa: monta texto e fala."""
    text = _build_greeting_text()
    print(f"  🗣️  {text}")
    _speak_elevenlabs(text)
