import pyray as pr

class HelperUI:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.valid_notes = set()
        self.current_root = 0
        self.key_width = 40

    def update_map(self, root, intervals):
        """
        Recibe la raíz (0-11) y la lista de intervalos de la escala.
        Ejemplo: root=0, intervals=[0, 2, 4, 5, 7, 9, 11] (Mayor)
        """
        self.current_root = root
        # Calculamos las notas reales de la escala en una octava cromática
        self.valid_notes = set([(root + i) % 12 for i in intervals])

    def draw(self):
        
        
        # Dibujamos una octava cromática fija
        for i in range(12):
            # Usamos self.current_root en lugar de self.root_val
            if i == self.current_root:
                color = pr.YELLOW
            elif i in self.valid_notes:
                color = pr.GREEN
            else:
                color = pr.DARKGRAY
            
            x = self.x + (i * 30)
            x = self.x + (i * self.key_width)
            
            # Dibujamos tecla (un poco más pequeña que la del piano)
            pr.draw_rectangle(x, self.y, self.key_width - 2, 30, color)
            pr.draw_rectangle_lines(x, self.y, self.key_width - 2, 30, pr.DARKGRAY)
