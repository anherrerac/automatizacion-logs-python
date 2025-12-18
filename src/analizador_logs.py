# analizador_logs.py

# Ruta del archivo de logs
ruta_logs = "logs/logs_ejemplo.txt"

# Diccionario para contar eventos por tipo
conteo = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0,
    "CRITICAL": 0
}

# Leer y analizar el archivo
with open(ruta_logs, "r", encoding="utf-8") as archivo:
    for linea in archivo:
        # Revisamos si la línea contiene las palabras clave
        if "INFO" in linea:
            conteo["INFO"] += 1
        elif "WARNING" in linea:
            conteo["WARNING"] += 1
        elif "ERROR" in linea:
            conteo["ERROR"] += 1
        elif "CRITICAL" in linea:
            conteo["CRITICAL"] += 1

# Mostrar resultados
print("Resumen de eventos:")
print("--------------------")
for tipo, cantidad in conteo.items():
    print(f"{tipo}: {cantidad}")
