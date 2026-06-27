from src.scales_data import SCALES, scale_names
import pyray as pr

class MenuManager:
    def __init__(self):
        self.selected_index = 0
        self.grupo_idx = 0
        # Dividimos las escalas en grupos de 5 (ajusta este número si quieres)
        self.tamano_grupo = 5
        self.grupos = [scale_names[i:i + self.tamano_grupo] for i in range(0, len(scale_names), self.tamano_grupo)]

    def update(self):
        cambio = False
        
        # Navegación entre grupos (Izquierda/Derecha)
        if pr.is_key_pressed(pr.KEY_RIGHT):
            self.grupo_idx = (self.grupo_idx + 1) % len(self.grupos)
            self.selected_index = 0 # Resetear selección al cambiar grupo
            cambio = True
        if pr.is_key_pressed(pr.KEY_LEFT):
            self.grupo_idx = (self.grupo_idx - 1) % len(self.grupos)
            self.selected_index = 0
            cambio = True
            
        # Navegación dentro del grupo (Arriba/Abajo)
        grupo_actual = self.grupos[self.grupo_idx]
        if pr.is_key_pressed(pr.KEY_UP):
            self.selected_index = (self.selected_index - 1) % len(grupo_actual)
            cambio = True
        if pr.is_key_pressed(pr.KEY_DOWN):
            self.selected_index = (self.selected_index + 1) % len(grupo_actual)
            cambio = True
            
        return cambio

    def draw(self):
        pr.draw_rectangle(550, 50, 300, 350, pr.LIGHTGRAY)
        pr.draw_text(f"GRUPO {self.grupo_idx + 1}", 570, 60, 15, pr.DARKBLUE)
        
        grupo_actual = self.grupos[self.grupo_idx]
        for i, name in enumerate(grupo_actual):
            y = 90 + (i * 25)
            color = pr.MAROON if i == self.selected_index else pr.BLACK
            pr.draw_text(name, 580, y, 20, color)
        
        # Dentro de la función draw() de MenuManager
        pr.draw_rectangle(610, 370, 100, 5, pr.DARKGRAY)
        # Dibujar barrita de progreso visual del grupo
        progreso = (self.grupo_idx / (len(self.grupos) - 1)) * 100
        pr.draw_rectangle(610, 370, int(progreso), 5, pr.MAROON)
            
    def get_selected_scale(self):
        # Obtenemos el nombre basado en la selección actual del grupo
        name = self.grupos[self.grupo_idx][self.selected_index]
        return SCALES[name]
    
    def draw_status(self):
        # Fondo del panel de información
        pr.draw_rectangle(10, 400, 780, 40, pr.DARKGRAY)
        
        # Obtenemos el nombre y la fórmula (asumiendo la estructura de grupos)
        selected_name = self.grupos[self.grupo_idx][self.selected_index]
        intervals = self.get_selected_scale()
        
        # Dibujamos
        pr.draw_text(f"ESCALA: {selected_name.upper()}", 20, 410, 20, pr.RAYWHITE)
        pr.draw_text(f"Intervalos: {str(intervals)}", 350, 410, 18, pr.YELLOW)
