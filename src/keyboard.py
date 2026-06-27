import pyray as pr

class PianoKeyboard:
    def __init__(self, start_x, start_y):
        self.start_x = start_x
        self.start_y = start_y
        self.key_width = 40
        self.key_height = 150
        self.active_keys = set()
        # 12 notas: C, C#, D, D#, E, F, F#, G, G#, A, A#, B
        self.notes = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        # Definimos colores: False=Blanca (normal), True=Negra (sostenido)
        self.is_sharp = [False, True, False, True, False, False, True, False, True, False, True, False]
    
    def draw(self):
        # Dibujamos las 12 teclas
        for i in range(12):
            x = self.start_x + (i * self.key_width)
            
            # 1. Definimos el color base
            if i in self.active_keys:
                color = pr.YELLOW  # O el color que prefieras para la tecla activa
            else:
                color = pr.BLACK if self.is_sharp[i] else pr.WHITE
            
            # 2. Dibujar cuerpo de la tecla
            pr.draw_rectangle(x, self.start_y, self.key_width, self.key_height, color)
            pr.draw_rectangle_lines(x, self.start_y, self.key_width, self.key_height, pr.DARKGRAY)
            
            # 3. Etiqueta de la nota
            # Si la tecla está activa, podemos poner el texto en un color que contraste mejor
            text_color = pr.RED if i in self.active_keys else (pr.GRAY if not self.is_sharp[i] else pr.WHITE)
            pr.draw_text(self.notes[i], x + 5, self.start_y + 120, 10, text_color)
            
    def get_pressed_note(self, mouse_x, mouse_y):
        """Devuelve el índice de la nota si se hace clic, o -1"""
        if self.start_y <= mouse_y <= self.start_y + self.key_height:
            index = (mouse_x - self.start_x) // self.key_width
            if 0 <= index < 12:
                return index
        return -1
    
    def update_helper_map(self, scaler):
        """Calcula el mapa de colores basado en la escala actual"""
        self.valid_indices = set(scaler.current_scale)
    
    def set_key_active(self, note_idx, is_active):
        """Marca una tecla como activa o inactiva."""
        if is_active:
            self.active_keys.add(note_idx)
        else:
            self.active_keys.discard(note_idx)
