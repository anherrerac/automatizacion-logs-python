# ejecutar.py
import os

# Cambiar al directorio raíz del proyecto
ruta_base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ruta_base)

print(f"Ejecutando desde: {os.getcwd()}")

# Ejecutar analizador
os.system("python src/generar_reporte.py")

print("\nAutomatización finalizada.")