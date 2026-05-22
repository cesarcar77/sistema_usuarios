from app.usuarios.validaciones import validar_nombre, validar_edad

# Base de datos temporal en memoria
usuarios_db = []

def registrar_usuario(nombre: str, edad_str: str, email: str):
    """Registra un usuario aplicando las validaciones previas."""
    # Aplicar reglas de validación
    nombre_validado = validar_nombre(nombre)
    edad_validada = validar_edad(edad_str)
    
    # Crear estructura del usuario
    nuevo_usuario = {
        "id": len(usuarios_db) + 1,
        "nombre": nombre_validado,
        "edad": edad_validada,
        "email": email.strip()
    }
    
    usuarios_db.append(nuevo_usuario)
    print(f"\n[Éxito]: Usuario '{nombre_validado}' registrado correctamente.")

def listar_usuarios():
    """Muestra en consola todos los usuarios registrados."""
    if not usuarios_db:
        print("\n[Info]: No hay usuarios registrados en el sistema.")
        return
    
    print("\n--- LISTADO DE USUARIOS ---")
    for u in usuarios_db:
        print(f"ID: {u['id']} | Nombre: {u['nombre']} | Edad: {u['edad']} | Email: {u['email']}")

def buscar_usuario(nombre_busqueda: str):
    """Busca usuarios cuyo nombre coincida parcialmente (case-insensitive)."""
    termino = nombre_busqueda.strip().lower()
    resultados = [u for u in usuarios_db if termino in u['nombre'].lower()]
    
    if not resultados:
        print(f"\n[Info]: No se encontraron usuarios que coincidan con '{nombre_busqueda}'.")
        return
    
    print(f"\n--- RESULTADOS DE BÚSQUEDA ('{nombre_busqueda}') ---")
    for u in resultados:
        print(f"ID: {u['id']} | Nombre: {u['nombre']} | Edad: {u['edad']} | Email: {u['email']}")