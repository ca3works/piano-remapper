import pyray as pr
from src.keyboard import PianoKeyboard

class InputHandler:
    def __init__(self, piano):
        self.piano = piano
        # Mapeamos teclas físicas a índices de notas (0 a 11)
        # Ajusta este mapa según tu preferencia de teclado
        self.key_mapping = {
            pr.KEY_Z: 0,  # C
            pr.KEY_S: 1,  # C#
            pr.KEY_X: 2,  # D
            pr.KEY_D: 3,  # D#
            pr.KEY_C: 4,  # E
            pr.KEY_V: 5,  # F
            pr.KEY_G: 6,  # F#
            pr.KEY_B: 7,  # G
            pr.KEY_H: 8,  # G#
            pr.KEY_N: 9,  # A
            pr.KEY_J: 10, # A#
            pr.KEY_M: 11  # B
        }
        self.active_keys = set()

    def update(self):
        """Detecta qué teclas físicas están siendo presionadas"""
        self.active_keys.clear()
        for key, note_idx in self.key_mapping.items():
            if pr.is_key_down(key):
                self.active_keys.add(note_idx)

    def draw_overlays(self):
        """Dibuja el círculo naranja sobre las notas activas"""
        for note_idx in self.active_keys:
            # Calcular posición centrada en la tecla
            x = self.piano.start_x + (note_idx * self.piano.key_width) + (self.piano.key_width / 2)
            y = self.piano.start_y + (self.piano.key_height / 2)
            
            # Dibujar el círculo indicador
            pr.draw_circle(int(x), int(y), 15, pr.ORANGE)
