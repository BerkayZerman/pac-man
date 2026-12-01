"""Bellek içinde üretilen kısa ses efektleri."""

import math
import struct

import pygame

RATE = 44100


def _tone(freq, duration, volume=0.15, kind="square", end_freq=None):
    count = int(RATE * duration)
    data = bytearray()
    phase = 0.0
    for index in range(count):
        progress = index / count
        frequency = freq if end_freq is None else freq + (end_freq - freq) * progress
        phase += 2 * math.pi * frequency / RATE
        wave = math.sin(phase)
        if kind == "square":
            value = 1.0 if wave >= 0 else -1.0
        elif kind == "saw":
            value = (phase / math.pi) % 2 - 1
        else:
            value = wave
        sample = max(-1.0, min(1.0, value * volume))
        data.extend(struct.pack("<h", int(sample * 32767)))
    return bytes(data)


class _SilentSound:
    """Ses donanımı yoksa kullanılan sessiz yer tutucu."""

    def play(self, *args, **kwargs):
        return None

    def set_volume(self, *args, **kwargs):
        return None


def init():
    """Mixer'ı başlatır ve efekt sözlüğünü döndürür."""
    try:
        pygame.mixer.init(frequency=RATE, size=-16, channels=1)
    except pygame.error:
        silent = _SilentSound()
        return {name: silent for name in (
            "pellet", "power", "key", "door", "eat_ghost", "death", "level", "start"
        )}

    return {
        "pellet": pygame.mixer.Sound(buffer=_tone(880, 0.05, 0.10)),
        "power": pygame.mixer.Sound(buffer=_tone(220, 0.28, 0.18, "saw", 660)),
        "key": pygame.mixer.Sound(buffer=_tone(660, 0.08, 0.14, "square", 990)),
        "door": pygame.mixer.Sound(buffer=_tone(160, 0.35, 0.20, "square", 480)),
        "eat_ghost": pygame.mixer.Sound(buffer=_tone(300, 0.16, 0.18, "square", 900)),
        "death": pygame.mixer.Sound(buffer=_tone(500, 0.55, 0.20, "saw", 90)),
        "level": pygame.mixer.Sound(buffer=_tone(440, 0.40, 0.16, "square", 880)),
        "start": pygame.mixer.Sound(buffer=_tone(330, 0.20, 0.14, "square", 660)),
    }
