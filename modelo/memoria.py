#crea funciones para la memoria de la calculadora

class memory:
    def __init__(self):
        self.valor = 0

    def guardar(self, value):
        self.valor = value

    def recuperar(self):
        return self.valor
    
    def sumar(self, value):
        self.valor += value
        
    def restar(self, value):
        self.valor -= value

    def clear(self):
        self.valor = 0