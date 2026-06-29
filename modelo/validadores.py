#Manejo de errores y validaciones para la calculadora

def validate_input(expression):
    # Validar que la expresión no esté vacía
    if not expression:
        raise ValueError("La expresión no puede estar vacía.")
    
    # Validar que la expresión s|olo contenga caracteres permitidos
    allowed_characters = "0123456789+-*/().^"
    for char in expression:
        if char not in allowed_characters:
            raise ValueError(f"Carácter no permitido: {char}")
    
    # Validar que los paréntesis estén balanceados
    if expression.count('(') != expression.count(')'):
        raise ValueError("Los paréntesis no están balanceados.")
    
    # Validar que la expresión no termine con un operador
    if expression[-1] in "+-*/^":
        raise ValueError("La expresión no puede terminar con un operador.")
    
    return True