# vista/interfaz.py
import tkinter as tk
from controlador.eventos import Controlador

class Interfaz:
    def __init__(self):
        self.interface = tk.Tk()
        self.interface.title("Calculadora Científica")
        self.interface.geometry("700x500")
        
        # Crear controlador
        self.controlador = Controlador(self)
        
        # ========== DISPLAY ==========
        self.frame_display = tk.Frame(self.interface)
        self.frame_display.pack(pady=20)
        
        self.caja_texto = tk.Entry(
            self.frame_display, 
            state="readonly", 
            font=("Arial", 20), 
            width=25,
            justify="right"
        )
        self.caja_texto.pack()
        self.caja_texto.config(state="normal")
        self.caja_texto.delete(0, tk.END)
        self.caja_texto.insert(0, "0")
        self.caja_texto.config(state="readonly")
        
        # Indicador de operación (opcional)
        self.operacion_indicador = tk.Label(self.interface, text="", font=("Arial", 10))
        self.operacion_indicador.pack()
        
        # Indicador de modo DEG/RAD
        self.modo_indicador = tk.Label(self.interface, text="", font=("Arial", 10))
        self.modo_indicador.pack()
        
        # ========== FRAME DE BOTONES ==========
        self.frame = tk.Frame(self.interface)
        self.frame.pack()
        
        # ========== CONECTAR TODOS LOS BOTONES ==========
        # Cada botón debe llamar a su método correspondiente en controlador
        
        # FILA 0: Funciones científicas
        btn_sin = tk.Button(self.frame, text="sin", width=5, height=2,
                           command=self.controlador.boton_seno)
        btn_sin.grid(row=0, column=0, padx=3, pady=3)
        
        btn_cos = tk.Button(self.frame, text="cos", width=5, height=2,
                           command=self.controlador.boton_coseno)
        btn_cos.grid(row=0, column=1, padx=3, pady=3)
        
        btn_tan = tk.Button(self.frame, text="tan", width=5, height=2,
                           command=self.controlador.boton_tangente)
        btn_tan.grid(row=0, column=2, padx=3, pady=3)
        
        btn_log = tk.Button(self.frame, text="log", width=5, height=2,
                           command=self.controlador.boton_log)
        btn_log.grid(row=0, column=3, padx=3, pady=3)
        
        
        btn_ln = tk.Button(self.frame, text="ln", width=5, height=2,
                          command=self.controlador.boton_ln)
        btn_ln.grid(row=0, column=4, padx=3, pady=3)
        
        btn_raiz = tk.Button(self.frame, text="√", width=5, height=2,
                            command=self.controlador.boton_raiz)
        btn_raiz.grid(row=0, column=5, padx=3, pady=3)
        
        btn_potencia = tk.Button(self.frame, text="^", width=5, height=2,
                                command=lambda: self.controlador.boton_operacion("^"))
        btn_potencia.grid(row=0, column=6, padx=3, pady=3)
        
        btn_pi = tk.Button(self.frame, text="π", width=5, height=2,
                          command=self.controlador.boton_pi)
        btn_pi.grid(row=0, column=7, padx=3, pady=3)
        
        # FILA 1: Números 1-3 y operadores
        btn_1 = tk.Button(self.frame, text="1", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("1"))
        btn_1.grid(row=1, column=0, padx=3, pady=3)
        
        btn_2 = tk.Button(self.frame, text="2", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("2"))
        btn_2.grid(row=1, column=1, padx=3, pady=3)
        
        btn_3 = tk.Button(self.frame, text="3", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("3"))
        btn_3.grid(row=1, column=2, padx=3, pady=3)
        
        btn_division = tk.Button(self.frame, text="/", width=5, height=2,
                                command=lambda: self.controlador.boton_operacion("/"))
        btn_division.grid(row=1, column=3, padx=3, pady=3)
        
        btn_memoria_positiva = tk.Button(self.frame, text="M+", width=5, height=2,
                                        command=self.controlador.boton_memoria_sumar)
        btn_memoria_positiva.grid(row=1, column=4, padx=3, pady=3)
        
        btn_memoria_negativa = tk.Button(self.frame, text="M-", width=5, height=2,
                                        command=self.controlador.boton_memoria_restar)
        btn_memoria_negativa.grid(row=1, column=5, padx=3, pady=3)
        
        btn_memoria_recall = tk.Button(self.frame, text="MR", width=5, height=2,
                                      command=self.controlador.boton_memoria_recuperar)
        btn_memoria_recall.grid(row=1, column=6, padx=3, pady=3)
        
        # FILA 2: Números 4-6 y operadores
        btn_4 = tk.Button(self.frame, text="4", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("4"))
        btn_4.grid(row=2, column=0, padx=3, pady=3)
        
        btn_5 = tk.Button(self.frame, text="5", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("5"))
        btn_5.grid(row=2, column=1, padx=3, pady=3)
        
        btn_6 = tk.Button(self.frame, text="6", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("6"))
        btn_6.grid(row=2, column=2, padx=3, pady=3)
        
        btn_multiplicacion = tk.Button(self.frame, text="*", width=5, height=2,
                                      command=lambda: self.controlador.boton_operacion("*"))
        btn_multiplicacion.grid(row=2, column=3, padx=3, pady=3)
        
        btn_memoria_clear = tk.Button(self.frame, text="MC", width=5, height=2,
                                     command=self.controlador.boton_memoria_limpiar)
        btn_memoria_clear.grid(row=2, column=4, padx=3, pady=3)
        
        btn_parentesis_abre = tk.Button(self.frame, text="(", width=5, height=2,
                                       command=lambda: self.controlador.boton_numero("("))  # Mejor implementar
        btn_parentesis_abre.grid(row=2, column=5, padx=3, pady=3)
        
        btn_parentesis_cierra = tk.Button(self.frame, text=")", width=5, height=2,
                                         command=lambda: self.controlador.boton_numero(")"))
        btn_parentesis_cierra.grid(row=2, column=6, padx=3, pady=3)
        
        # FILA 3: Números 7-9 y operadores
        btn_7 = tk.Button(self.frame, text="7", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("7"))
        btn_7.grid(row=3, column=0, padx=3, pady=3)
        
        btn_8 = tk.Button(self.frame, text="8", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("8"))
        btn_8.grid(row=3, column=1, padx=3, pady=3)
        
        btn_9 = tk.Button(self.frame, text="9", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("9"))
        btn_9.grid(row=3, column=2, padx=3, pady=3)
        
        btn_resta = tk.Button(self.frame, text="-", width=5, height=2,
                             command=lambda: self.controlador.boton_operacion("-"))
        btn_resta.grid(row=3, column=3, padx=3, pady=3)
        
        btn_suma = tk.Button(self.frame, text="+", width=5, height=2,
                             command=lambda: self.controlador.boton_operacion("+"))
        btn_suma.grid(row=3, column=4, padx=3, pady=3)
        
        
        btn_mas_menos = tk.Button(self.frame, text="+/-", width=5, height=2,
                                 command=self.controlador.boton_cambiar_signo)
        btn_mas_menos.grid(row=3, column=5, padx=3, pady=3)
        
        btn_porcentaje = tk.Button(self.frame, text="%", width=5, height=2,
                                  command=self.controlador.boton_porcentaje)
        btn_porcentaje.grid(row=3, column=6, padx=3, pady=3)
        
        
        # FILA 4: Número 0 y funciones especiales
        btn_0 = tk.Button(self.frame, text="0", width=5, height=2,
                         command=lambda: self.controlador.boton_numero("0"))
        btn_0.grid(row=4, column=0, padx=3, pady=3)
        
        btn_doble_cero = tk.Button(self.frame, text="00", width=5, height=2,
                                  command=lambda: self.controlador.boton_numero("00"))
        btn_doble_cero.grid(row=4, column=1, padx=3, pady=3)
        
        btn_punto = tk.Button(self.frame, text=".", width=5, height=2,
                             command=self.controlador.boton_punto)
        btn_punto.grid(row=4, column=2, padx=3, pady=3)
        
        btn_igual = tk.Button(self.frame, text="=", width=5, height=2,
                             command=self.controlador.boton_igual)
        btn_igual.grid(row=4, column=3, padx=3, pady=3)
        
        btn_clear = tk.Button(self.frame, text="C", width=5, height=2,
                             command=self.controlador.boton_limpiar)
        btn_clear.grid(row=4, column=4, padx=3, pady=3)
        
        btn_deg = tk.Button(self.frame, text="deg", width=5, height=2,
                           command=self.controlador.boton_log)
        btn_deg.grid(row=4, column=5, padx=3, pady=3)
        
        btn_off = tk.Button(self.frame, text="OFF", width=5, height=2,
                           command=self.controlador.boton_off)
        btn_off.grid(row=4, column=6, padx=3, pady=3)
        
        # ========== INICIAR ==========
        self.interface.mainloop()
    
    # ========== MÉTODOS QUE USA EL CONTROLADOR ==========
    
    def actualizar_display(self, texto):
        """Actualiza el display con el texto proporcionado"""
        self.caja_texto.config(state="normal")
        self.caja_texto.delete(0, tk.END)
        self.caja_texto.insert(0, texto)
        self.caja_texto.config(state="readonly")
    
    def mostrar_operacion(self, operacion):
        """Muestra la operación pendiente en el indicador"""
        self.operacion_indicador.config(text=f"Operación: {operacion}")
    
    def limpiar_indicador_operacion(self):
        """Limpia el indicador de operación"""
        self.operacion_indicador.config(text="")
    
    def actualizar_modo_angulo(self, modo):
        """Actualiza el indicador de modo DEG/RAD"""
        self.modo_indicador.config(text=modo)
    
    def mostrar_mensaje(self, mensaje):
        """Muestra un mensaje temporal en el indicador de operación"""
        self.operacion_indicador.config(text=mensaje)
        # Opcional: limpiar después de 1 segundo
        self.interface.after(1000, self.limpiar_indicador_operacion)
    
    def cerrar_aplicacion(self):
        """Cierra la aplicación"""
        self.interface.quit()
        self.interface.destroy()