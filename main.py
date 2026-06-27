import pyray as pr
from src.keyboard import PianoKeyboard
from src.input_notes import InputHandler
from src.midi_output import MIDIOutput
from src.scale_manager import ScaleManager
from src.menu_ui import MenuManager
from src.helper_ui import HelperUI
from src.chord_player import ChordPlayer
from src.midi_input import MIDIInputHandler

def main():
    pr.init_window(800, 450, "MIDI Melody Remapper")
    
    piano = PianoKeyboard(50, 200)
    helper = HelperUI(50, 140) 
    helper.key_width = 40
    handler = InputHandler(piano)
    midi = MIDIOutput("Python-MIDI-Out")
    scaler = ScaleManager()
    menu = MenuManager()
    chord_player = ChordPlayer(scaler)
    midi_in = MIDIInputHandler()
    
    # Mapeo de teclas para transposición (1-0, -, =)
    keys_root = {
        pr.KEY_ONE: 60, pr.KEY_TWO: 61, pr.KEY_THREE: 62, pr.KEY_FOUR: 63,
        pr.KEY_FIVE: 64, pr.KEY_SIX: 65, pr.KEY_SEVEN: 66, pr.KEY_EIGHT: 67,
        pr.KEY_NINE: 68, pr.KEY_ZERO: 69, pr.KEY_MINUS: 70, pr.KEY_EQUAL: 71
    }
    
    modo_acordes = False
    notas_enviadas = set()
    chord_tracker = {}
    
    # Sincronización inicial
    piano.update_helper_map(scaler)
    helper.update_map(scaler.current_root % 12, scaler.current_scale)

    while not pr.window_should_close():
        handler.update()
        
        # 1. Transposición (Raíz)
        for key, val in keys_root.items():
            if pr.is_key_pressed(key):
                scaler.set_root(val)
                piano.update_helper_map(scaler)
                helper.update_map(scaler.current_root % 12, scaler.current_scale)
        
        # 2. Toggle modo acordes
        if pr.is_key_pressed(pr.KEY_LEFT_SHIFT): 
            modo_acordes = not modo_acordes
        
        # 3. Procesar Menú
        if menu.update():
            scaler.set_scale(menu.get_selected_scale())
            piano.update_helper_map(scaler)
            helper.update_map(scaler.current_root % 12, scaler.current_scale)
            
        # 4. Procesar MIDI Físico (Input)
        for msg in midi_in.get_messages():
            if msg.type == 'note_on' and msg.velocity > 0:
                if scaler.is_note_in_scale(msg.note % 12):
                    midi_note = scaler.get_midi_note(msg.note)
                    midi.send_note_on(midi_note)
                    notas_enviadas.add(midi_note)
                    piano.set_key_active(msg.note % 12, True) 
            
            elif msg.type == 'note_off' or (msg.type == 'note_on' and msg.velocity == 0):
                midi_note = scaler.get_midi_note(msg.note)
                if midi_note in notas_enviadas:
                    midi.send_note_off(midi_note)
                    notas_enviadas.remove(midi_note)
                    piano.set_key_active(msg.note % 12, False)

        # 5. Procesamiento Teclado PC
        for key, note_idx in handler.key_mapping.items():
            if pr.is_key_pressed(key) and scaler.is_note_in_scale(note_idx):
                if not modo_acordes:
                    midi_note = scaler.get_midi_note(note_idx)
                    midi.send_note_on(midi_note)
                    notas_enviadas.add(midi_note)
                    piano.set_key_active(note_idx, True)
                else:
                    chord = chord_player.get_chord(note_idx)
                    for n in chord: midi.send_note_on(n)
                    chord_tracker[key] = chord
            
            elif pr.is_key_released(key):
                if not modo_acordes:
                    midi_note = scaler.get_midi_note(note_idx)
                    if midi_note in notas_enviadas:
                        midi.send_note_off(midi_note)
                        notas_enviadas.remove(midi_note)
                        piano.set_key_active(note_idx, False)
                elif key in chord_tracker:
                    for n in chord_tracker[key]: midi.send_note_off(n)
                    del chord_tracker[key]

        # 6. Renderizado
        pr.begin_drawing()
        pr.clear_background(pr.RAYWHITE)
        piano.draw()
        helper.draw()
        menu.draw()
        
        info_text = scaler.get_info()
        pr.draw_text(info_text, 50, 20, 20, pr.DARKGRAY)
        
        if hasattr(menu, 'draw_status'):
            menu.draw_status()
        pr.end_drawing()

    midi.close()
    pr.close_window()

if __name__ == "__main__":
    main()
