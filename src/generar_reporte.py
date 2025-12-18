# generar_reporte.py

ruta_logs = "logs/logs_ejemplo.txt"
ruta_salida = "output/reporte.txt"

conteo = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0,
    "CRITICAL": 0
}

# Leer el archivo y contar eventos
with open(ruta_logs, "r", encoding="utf-8") as archivo:
    for linea in archivo:
        if "INFO" in linea:
            conteo["INFO"] += 1
        elif "WARNING" in linea:
            conteo["WARNING"] += 1
        elif "ERROR" in linea:
            conteo["ERROR"] += 1
        elif "CRITICAL" in linea:
            conteo["CRITICAL"] += 1

# Crear el archivo de salida
with open(ruta_salida, "w", encoding="utf-8") as salida:
    salida.write("REPORTE DE LOGS\n")
    salida.write("--------------------\n")
    for tipo, cantidad in conteo.items():
        salida.write(f"{tipo}: {cantidad}\n")

print(f"Reporte generado correctamente en: {ruta_salida}")
