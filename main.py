import threading
from jarvis.clap_detector import ClapDetector
from jarvis.greeting import greet
from jarvis.workspace import setup_workspace

BANNER = """
╔═══════════════════════════════════════════╗
║                                           ║
║          J.A.R.V.I.S.  v1.0              ║
║     Just A Rather Very Intelligent        ║
║              System                       ║
║                                           ║
╚═══════════════════════════════════════════╝
"""


def activate():
    """Executa a ativação: saudação + workspace em paralelo."""
    print("\n⚡ Ativação detectada!\n")

    greeting_thread = threading.Thread(target=greet)
    workspace_thread = threading.Thread(target=setup_workspace)

    greeting_thread.start()
    workspace_thread.start()

    greeting_thread.join()
    workspace_thread.join()

    print("\n✅ Sistema ativado. Tenha um excelente dia, senhor.\n")


def main():
    print(BANNER)
    detector = ClapDetector()

    print("🎤 Microfone ativo. Aguardando duas palmas para ativação...\n")
    print("   (Pressione Ctrl+C para encerrar)\n")

    try:
        while True:
            detector.wait_for_double_clap()
            activate()
            print("🎤 Aguardando próxima ativação...\n")
    except KeyboardInterrupt:
        print("\n👋 J.A.R.V.I.S. encerrado. Até a próxima, senhor.")


if __name__ == "__main__":
    main()
