import subprocess
import time
from .config import SPOTIFY_URI, VSCODE_PATH, BROWSER_URL


def _run_applescript(script: str) -> None:
    """Executa um AppleScript."""
    subprocess.run(["osascript", "-e", script], capture_output=True)


def open_spotify() -> None:
    """Abre o Spotify e toca a música configurada."""
    subprocess.run(["open", SPOTIFY_URI], capture_output=True)


def open_vscode() -> None:
    """Abre o VS Code no workspace configurado."""
    subprocess.run(["code", VSCODE_PATH], capture_output=True)


def open_browser() -> None:
    """Abre o browser na URL configurada."""
    subprocess.run(["open", BROWSER_URL], capture_output=True)


def _fullscreen_app(app_name: str, process_name: str) -> None:
    """Coloca um app em tela cheia (macOS native fullscreen)."""
    _run_applescript(f'''
        tell application "{app_name}"
            activate
        end tell
        delay 1
        tell application "System Events"
            tell process "{process_name}"
                set frontmost to true
                -- Entra em tela cheia via menu View > Enter Full Screen
                -- Ou via atalho Ctrl+Cmd+F
                keystroke "f" using {{control down, command down}}
            end tell
        end tell
    ''')


def position_windows() -> None:
    """Coloca cada app em tela cheia em sua respectiva tela.

    Tela 1 (principal Retina): VS Code
    Tela 2: Browser
    Tela 3: Spotify
    """
    time.sleep(3)

    _fullscreen_app("Visual Studio Code", "Code")
    time.sleep(1.5)

    # Detecta o browser padrão e coloca em fullscreen
    _run_applescript('''
        tell application "System Events"
            set browserProcs to every process whose name contains "Chrome" or name contains "Safari" or name contains "Firefox" or name contains "Arc"
            if length of browserProcs > 0 then
                set browserProc to item 1 of browserProcs
                set browserName to name of browserProc
                set frontmost of browserProc to true
                delay 0.5
                keystroke "f" using {control down, command down}
            end if
        end tell
    ''')
    time.sleep(1.5)

    _fullscreen_app("Spotify", "Spotify")


def setup_workspace() -> None:
    """Abre todos os apps e posiciona nas telas."""
    print("  🎵 Abrindo Spotify...")
    open_spotify()

    print("  💻 Abrindo VS Code...")
    open_vscode()

    print("  🌐 Abrindo GitHub...")
    open_browser()

    print("  📐 Posicionando janelas...")
    position_windows()

    print("  ✅ Workspace pronto!")
