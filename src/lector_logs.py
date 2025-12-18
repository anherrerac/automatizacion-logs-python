# lector_logs.py

# Ruta del archivo de logs
ruta_logs = "logs/logs_ejemplo.txt"

# Abrir el archivo y leer su contenido
with open(ruta_logs, "r") as archivo:
    contenido = archivo.readlines()

# Imprimir cada línea
for linea in contenido:
    print(linea.strip())
