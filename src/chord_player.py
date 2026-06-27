class ChordPlayer:
    def __init__(self, scaler):
        self.scaler = scaler
        self.tipos_acordes = {
            "Mayor": [0, 4, 7], "Menor": [0, 3, 7], "Maj7": [0, 4, 7, 11],
            "Min7": [0, 3, 7, 10], "Dom7": [0, 4, 7, 10], "Min7b5": [0, 3, 6, 10],
            "Dim": [0, 3, 6], "Aug": [0, 4, 8], "Sus2": [0, 2, 7], "Sus4": [0, 5, 7]
        }
        self.nombres = list(self.tipos_acordes.keys())
        self.formulas = list(self.tipos_acordes.values())
        self.indice_actual = 0

    def set_formula_by_index(self, index):
        if 0 <= index < len(self.formulas):
            self.indice_actual = index

    def get_chord(self, note_idx):
        root_midi = self.scaler.get_midi_note(note_idx)
        return [root_midi + i for i in self.formulas[self.indice_actual]]

    def get_nombre_actual(self):
        return self.nombres[self.indice_actual]
