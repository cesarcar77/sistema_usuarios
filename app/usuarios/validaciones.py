def validar_nombre(nombre: str):
    """Valida que el nombre no esté vacío o compuesto solo de espacios."""
    if not nombre or nombre.strip() == "":
        raise ValueError("El nombre de usuario no puede estar vacío.")
    return nombre.strip()

def validar_edad(edad_str: str) -> int:
    """Valida que la edad sea un número entero válido y positivo."""
    try:
        edad = int(edad_str)
    except ValueError:
        raise ValueError("La edad debe ser un número entero válido.")
    
    if edad < 0 or edad > 120:
        raise ValueError("La edad ingresada no es realista (debe estar entre 0 y 120).")
    
    return edad