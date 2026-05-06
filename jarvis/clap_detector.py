import time
import numpy as np
import sounddevice as sd
from .config import (
    CLAP_THRESHOLD,
    CLAP_MIN_INTERVAL,
    CLAP_MAX_INTERVAL,
    SAMPLE_RATE,
    BLOCK_SIZE,
)


class ClapDetector:
    def __init__(self):
        self.last_clap_time = 0
        self.clap_count = 0
        self.activated = False

    def _is_clap(self, audio_block: np.ndarray) -> bool:
        """Detecta se o bloco de áudio contém uma palma (spike curto e alto)."""
        peak = np.max(np.abs(audio_block))
        return peak > CLAP_THRESHOLD

    def _process_block(self, indata, frames, time_info, status):
        """Callback chamado pelo sounddevice para cada bloco de áudio."""
        if status:
            return

        audio = indata[:, 0]  # mono
        if not self._is_clap(audio):
            return

        now = time.time()
        elapsed = now - self.last_clap_time

        if self.clap_count == 0:
            # Primeira palma
            self.clap_count = 1
            self.last_clap_time = now
        elif CLAP_MIN_INTERVAL <= elapsed <= CLAP_MAX_INTERVAL:
            # Segunda palma no intervalo correto
            self.clap_count = 0
            self.last_clap_time = 0
            self.activated = True
        elif elapsed > CLAP_MAX_INTERVAL:
            # Timeout - recomeça contagem, essa é a nova primeira palma
            self.clap_count = 1
            self.last_clap_time = now

    def wait_for_double_clap(self) -> None:
        """Bloqueia até detectar duas palmas consecutivas."""
        self.activated = False
        self.clap_count = 0
        self.last_clap_time = 0

        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            blocksize=BLOCK_SIZE,
            channels=1,
            callback=self._process_block,
        ):
            while not self.activated:
                # Reset se passou tempo demais desde a primeira palma
                if (
                    self.clap_count == 1
                    and time.time() - self.last_clap_time > CLAP_MAX_INTERVAL
                ):
                    self.clap_count = 0
                time.sleep(0.05)
