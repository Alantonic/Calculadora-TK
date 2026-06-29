# controlador/eventos.py

from modelo.calculadora import Calculator

class Controlador:
    def __init__(self, vista):
        self.vista = vista
        self.modelo = Calculator()
    
    # ========== NÚMEROS ==========
    
    def boton_numero(self, numero):
    #CORRECCIÓN: el método correcto es agregar_digito
        resultado = self.modelo.agregar_digito(numero)
    #CORRECCIÓN: el método de la vista es actualizar_display
        self.vista.actualizar_display(resultado)
    
    def boton_punto(self):
        resultado = self.modelo.agregar_punto()
        self.vista.actualizar_display(resultado)
    
    def boton_cambiar_signo(self):
        #CORRECCIÓN: el método es cambiar_signo
        resultado = self.modelo.cambiar_signo()
        self.vista.actualizar_display(resultado)
    
    # ========== OPERACIONES ==========
    
    def boton_operacion(self, operacion):
    # CORRECCIÓN: usar establecer_operacion (no calcular)
        resultado = self.modelo.establecer_operacion(operacion)
       #mostrar el resultado del modelo en el indicador
        self.vista.mostrar_operacion(resultado)
    
    def boton_igual(self):
        resultado = self.modelo.calcular()
        self.vista.actualizar_display(resultado)
        self.vista.limpiar_indicador_operacion()
    
    # ========== FUNCIONES CIENTÍFICAS ==========
    
    def boton_seno(self):
        resultado = self.modelo.seno()
        self.vista.actualizar_display(resultado)
    
    def boton_coseno(self):
        resultado = self.modelo.coseno()
        self.vista.actualizar_display(resultado)
    
    def boton_tangente(self):
        resultado = self.modelo.tangente()
        self.vista.actualizar_display(resultado)
    
    def boton_log(self):
        resultado = self.modelo.logaritmo()
        self.vista.actualizar_display(resultado)
    
    def boton_ln(self):
        resultado = self.modelo.logaritmo_natural()
        self.vista.actualizar_display(resultado)
    
    def boton_raiz(self):
        resultado = self.modelo.raiz_cuadrada()
        self.vista.actualizar_display(resultado)
    
    def boton_potencia(self):
        resultado = self.modelo.potencia()
        self.vista.actualizar_display(resultado)
    
    def boton_pi(self):
        resultado = self.modelo.constante_pi()
        self.vista.actualizar_display(resultado)
    
    def boton_porcentaje(self):
        resultado = self.modelo.porcentaje()
        self.vista.actualizar_display(resultado)
    
    def boton_modo_angulo(self):
        modo = self.modelo.cambiar_modo_angulo()
        self.vista.actualizar_modo_angulo(modo)
    
    # ========== MEMORIA ==========
    
    def boton_memoria_sumar(self):
        self.modelo.memoria_sumar()
        self.vista.mostrar_mensaje("M+")
    
    def boton_memoria_restar(self):
        self.modelo.memoria_restar()
        self.vista.mostrar_mensaje("M-")
    
    def boton_memoria_recuperar(self):
        resultado = self.modelo.memoria_recuperar()
        self.vista.actualizar_display(resultado)
    
    def boton_memoria_limpiar(self):
        self.modelo.memoria_limpiar()
        self.vista.mostrar_mensaje("MC")
    
    # ========== LIMPIEZA ==========
    
    def boton_limpiar(self):
        resultado = self.modelo.limpiar()
        self.vista.actualizar_display(resultado)
        self.vista.limpiar_indicador_operacion()
    
    def boton_off(self):
        self.vista.cerrar_aplicacion()