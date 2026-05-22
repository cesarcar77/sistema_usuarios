import os
from dotenv import load_dotenv

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Configurar variables accesibles para la app (REVISA QUE ESTÉN IGUALES)
APP_NAME = os.getenv("APP_NAME", "Sistema Genérico")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
ADMIN_USER = os.getenv("ADMIN_USER", "admin")