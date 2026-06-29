# modelo/calculadora.py

class Calculator:
    def __init__(self):
        self.valor_actual = "0"          # Lo que se muestra en pantalla (string)
        self.valor_almacenado = 0.0      # Primer número de la operación (float)
        self.operacion_pendiente = None  # '+', '-', '*', '/'
        self.nuevo_numero = True         # Indica si se debe sobrescribir el display
        self.memoria = 0.0               # Memoria para M+, M-, MR, MC
    
    def agregar_digito(self, digito):
        """
        Añade un dígito al número actual.
        Retorna el nuevo valor para mostrarlo en el display.
        """
        if self.nuevo_numero:
            self.valor_actual = str(digito)
            self.nuevo_numero = False
        else:
            if self.valor_actual == "0":
                self.valor_actual = str(digito)
            else:
                self.valor_actual += str(digito)
        return self.valor_actual  # ← RETORNA para mostrar en display
    
    def agregar_punto(self):
        """
        Añade punto decimal.
        Retorna el nuevo valor para mostrarlo en el display.
        """
        if "." not in self.valor_actual:
            self.valor_actual += "."
            self.nuevo_numero = False
        return self.valor_actual  # ← RETORNA para mostrar en display
    
    def establecer_operacion(self, operacion):
        """
        Guarda la operación pendiente y el valor actual.
        Retorna un mensaje para mostrar en el indicador de operación.
        """
        self.valor_almacenado = float(self.valor_actual)
        self.operacion_pendiente = operacion
        self.nuevo_numero = True
        return f"{self.valor_almacenado} {operacion}"  # ← RETORNA para mostrar
    
    def calcular(self):
        """
        Ejecuta la operación pendiente.
        Retorna el resultado para mostrarlo en el display.
        """
        if self.operacion_pendiente is None:
            return self.valor_actual
        
        segundo = float(self.valor_actual)
        
        # Realizar la operación
        if self.operacion_pendiente == "+":
            resultado = self.valor_almacenado + segundo
        elif self.operacion_pendiente == "-":
            resultado = self.valor_almacenado - segundo
        elif self.operacion_pendiente == "*":
            resultado = self.valor_almacenado * segundo
        elif self.operacion_pendiente == "/":
            if segundo == 0:
                return "Error: División por cero"  # ← RETORNA error
            resultado = self.valor_almacenado / segundo
        else:
            return self.valor_actual
        
        # Formatear resultado (evitar .0 en números enteros)
        if resultado == int(resultado):
            self.valor_actual = str(int(resultado))
        else:
            self.valor_actual = str(resultado)
        
        # Reiniciar estado
        self.nuevo_numero = True
        self.operacion_pendiente = None
        
        return self.valor_actual  # ← RETORNA el resultado
    
    def limpiar(self):
        """
        Limpia todo el estado de la calculadora.
        Retorna "0" para mostrar en el display.
        """
        self.valor_actual = "0"
        self.valor_almacenado = 0.0
        self.operacion_pendiente = None
        self.nuevo_numero = True
        return "0"  # ← RETORNA "0"
    
    def cambiar_signo(self):
        """
        Cambia el signo del número actual.
        Retorna el nuevo valor para mostrarlo en el display.
        """
        if self.valor_actual != "0":
            if self.valor_actual.startswith("-"):
                self.valor_actual = self.valor_actual[1:]
            else:
                self.valor_actual = "-" + self.valor_actual
        return self.valor_actual  # ← RETORNA
    
    def raiz_cuadrada(self):
        """
        Calcula la raíz cuadrada.
        Retorna el resultado para mostrarlo en el display.
        """
        import math
        try:
            valor = float(self.valor_actual)
            if valor < 0:
                return "Error: Raíz negativa"  # ← RETORNA error
            resultado = math.sqrt(valor)
            self.valor_actual = str(resultado)
            self.nuevo_numero = True
            return self.valor_actual  # ← RETORNA resultado
        except:
            return "Error"  # ← RETORNA error
    
    # ========== MEMORIA ==========
    
    def memoria_sumar(self):
        """
        M+: Suma el valor actual a la memoria.
        Retorna el valor de memoria.
        """
        self.memoria += float(self.valor_actual)
        return self.memoria  # ← RETORNA
    
    def memoria_restar(self):
        """
        M-: Resta el valor actual de la memoria.
        Retorna el valor de memoria.
        """
        self.memoria -= float(self.valor_actual)
        return self.memoria  # ← RETORNA
    
    def memoria_recuperar(self):
        """
        MR: Recupera el valor de memoria al display.
        Retorna el valor de memoria para mostrarlo.
        """
        self.valor_actual = str(self.memoria)
        self.nuevo_numero = True
        return self.valor_actual  # ← RETORNA
    
    def memoria_limpiar(self):
        """
        MC: Limpia la memoria.
        Retorna 0.
        """
        self.memoria = 0.0
        return self.memoria  # ← RETORNA