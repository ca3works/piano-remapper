import mido

class MIDIInputHandler:
    def __init__(self, port_name=None):
        self.inport = None
        try:
            available = mido.get_input_names()
            print("Puertos disponibles:", available)
            
            # Buscamos primero el que contenga "V49"
            target_port = None
            for p in available:
                if "V49" in p and "In" in p: # Filtramos por tu teclado específico
                    target_port = p
                    break
            
            if target_port:
                self.inport = mido.open_input(target_port)
                print(f"ÉXITO: Conectado a {target_port}")
            else:
                print("No se encontró el teclado V49.")
                
        except Exception as e:
            print(f"Error al conectar MIDI: {e}")

    def get_messages(self):
        """Retorna una lista de mensajes MIDI recibidos."""
        messages = []
        if self.inport:
            for msg in self.inport.iter_pending():
                messages.append(msg)
        return messages
