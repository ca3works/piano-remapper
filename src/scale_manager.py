class ScaleManager:
    def __init__(self):
        self.current_scale = [0, 2, 4, 5, 7, 9, 11] # Grados de la escala
        self.current_root = 60 # Tónica (C4)

    def set_scale(self, intervals):
        self.current_scale = intervals

    def set_root(self, note_value):
        self.current_root = note_value

    def get_midi_note(self, note):
        """
        Mapeo directo: sin autotune.
        Toma una tecla blanca, extrae su grado (0-6) y octava,
        y devuelve la nota transpuesta a la escala y raíz actuales.
        """
        # 1. Definimos qué tecla blanca es qué grado (0-6)
        mapping = {0: 0, 2: 1, 4: 2, 5: 3, 7: 4, 9: 5, 11: 6}
        
        note_rel = note % 12
        if note_rel not in mapping:
            return note # Si no es blanca, devolvemos tal cual para no romper el programa

        degree = mapping[note_rel]
        octave = note // 12
        
        # 2. Transposición pura:
        # Usamos (self.current_root % 12) como referencia tonal
        # Sumamos el intervalo de la escala correspondiente al grado
        # Añadimos la octava del teclado físico
        midi_note = (self.current_root % 12) + self.current_scale[degree] + (octave * 12)
        
        # 3. Limitamos al rango MIDI legal para evitar el error de mido
        return max(0, min(127, int(midi_note)))

    def is_note_in_scale(self, note_idx):
        # Solo teclas blancas son válidas
        return (note_idx % 12) in [0, 2, 4, 5, 7, 9, 11]

    def get_info(self):
        # Mapeo simple de MIDI a nombre de nota
        notas = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
        tonalidad = notas[self.current_root % 12]
        
        # Mapeo simple de intervalos a nombre de modo
        # (Si tu menú usa otros nombres, ajusta esta lógica)
        return f"Tonalidad: {tonalidad}"
