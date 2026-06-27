class DiatonicChordPlayer:
    def __init__(self, scaler):
        self.scaler = scaler

    def get_diatonic_chord(self, note_idx):
        """
        Construye una tríada diatónica (1-3-5) buscando las notas 
        dentro de la escala activa del scaler.
        """
        # Obtenemos la raíz MIDI real (ya transpuesta por el scaler)
        root_midi = self.scaler.get_midi_note(note_idx)
        
        # Necesitamos encontrar las notas 3ra y 5ta que pertenecen a la escala.
        # En música, la tríada se forma con la 1ra, 3ra y 5ta nota de la escala.
        
        # 1. Identificamos el índice de la raíz dentro de la escala
        # Buscamos la nota en la escala basándonos en su valor relativo (midi % 12)
        base_octave = (root_midi // 12) * 12
        relative_note = root_midi % 12
        
        # Encontrar en qué posición de los intervalos está la raíz
        try:
            root_idx = self.scaler.current_scale.index(relative_note)
        except ValueError:
            # Si por alguna razón la nota no está en la escala, devolvemos tríada mayor por defecto
            return [root_midi, root_midi + 4, root_midi + 7]

        # 2. Obtenemos los índices de la 3ra y 5ta diatónica
        third_idx = (root_idx + 2) % len(self.scaler.current_scale)
        fifth_idx = (root_idx + 4) % len(self.scaler.current_scale)
        
        # 3. Convertimos a notas MIDI reales
        # Nota: Ajustamos la octava si el índice de la escala "da la vuelta"
        def get_midi_from_scale_idx(idx, current_root_idx):
            val = self.scaler.current_scale[idx]
            # Ajuste de octava si saltamos a una nota más baja en la escala
            octave_shift = 0
            if idx < current_root_idx:
                octave_shift = 12
            return base_octave + val + octave_shift

        third_midi = get_midi_from_scale_idx(third_idx, root_idx)
        fifth_midi = get_midi_from_scale_idx(fifth_idx, root_idx)
        
        return [root_midi, third_midi, fifth_midi]
