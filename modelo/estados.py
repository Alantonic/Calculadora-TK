#Crea clases para agregar estados a la calculadora (Angulo, inversión, shift, constante
# )

class CalculatorState:
    def __init__(self):
        self.angle_mode = 'DEG'  # Modo de ángulo (DEG, RAD, GRAD)
        self.inverted = False     # Estado de inversión
        self.shifted = False      # Estado de shift
        self.constants = {}       # Diccionario para almacenar constantes

    def toggle_angle_mode(self):
        if self.angle_mode == 'DEG':
            self.angle_mode = 'RAD'
        elif self.angle_mode == 'RAD':
            self.angle_mode = 'GRAD'
        else:
            self.angle_mode = 'DEG'

    def toggle_inversion(self):
        self.inverted = not self.inverted

    def toggle_shift(self):
        self.shifted = not self.shifted

    def add_constant(self, name, value):
        self.constants[name] = value

    def get_constant(self, name):
        return self.constants.get(name, None)