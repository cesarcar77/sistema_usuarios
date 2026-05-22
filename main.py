import sys
from app.config import settings
from app.usuarios import gestor

def mostrar_menu():
    print(f"\n=========================================")
    print(f"  {settings.APP_NAME} (v{settings.APP_VERSION})")
    print(f"  Administrador actual: {settings.ADMIN_USER}")
    print(f"=========================================")
    print("1. Registrar Usuario")
    print("2. Listar Usuarios")
    print("3. Buscar Usuario")
    print("4. Salir")
    print("=========================================")

def iniciar_programa():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            print("\n--- Registrar Nuevo Usuario ---")
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            email = input("Email: ")
            try:
                gestor.registrar_usuario(nombre, edad, email)
            except ValueError as e:
                print(f"\n[Error de Validación]: {e}")
                
        elif opcion == "2":
            gestor.listar_usuarios()
            
        elif opcion == "3":
            print("\n--- Buscar Usuario ---")
            nombre_buscar = input("Ingrese el nombre o parte de él: ")
            gestor.buscar_usuario(nombre_buscar)
            
        elif opcion == "4":
            print(f"\nGracias por usar {settings.APP_NAME}. ¡Hasta luego!")
            sys.exit()
        else:
            print("\n[Error]: Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    iniciar_programa()