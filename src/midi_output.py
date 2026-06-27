import mido

class MIDIOutput:
    def __init__(self, port_name="Virtual Port"):
        # Intentamos abrir el puerto virtual
        try:
            self.outport = mido.open_output(port_name, virtual=True)
            print(f"Puerto MIDI '{port_name}' abierto correctamente.")
        except Exception as e:
            print(f"Error al abrir puerto MIDI: {e}")
            self.outport = None

        # Diccionario para controlar qué notas están sonando
        self.active_notes = {}

    def send_note_on(self, note_number, velocity=64):
        if self.outport and note_number not in self.active_notes:
            msg = mido.Message('note_on', note=note_number, velocity=velocity)
            self.outport.send(msg)
            self.active_notes[note_number] = True

    def send_note_off(self, note_number):
        if self.outport and note_number in self.active_notes:
            msg = mido.Message('note_off', note=note_number, velocity=0)
            self.outport.send(msg)
            del self.active_notes[note_number]

    def close(self):
        if self.outport:
            self.outport.close()
