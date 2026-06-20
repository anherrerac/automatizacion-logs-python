# 🔐 Automatización de Logs en Python
 
Proyecto de automatización y análisis de logs en Python: clasifica eventos por severidad (INFO, WARNING, ERROR, CRITICAL) y genera reportes resumen automáticamente.
 
> 🎯 **Objetivo del proyecto:** automatizar la recolección de logs de seguridad del Visor de Eventos de Windows usando el Programador de Tareas, y procesarlos con este script para generar reportes periódicos de actividad sospechosa (intentos de login fallidos, errores críticos, etc.).
>
> 📌 **Estado actual:** el motor de clasificación y generación de reportes ya está funcionando sobre un archivo de log de ejemplo. La integración directa con el Visor de Eventos de Windows está en el roadmap (ver sección de Próximos pasos).
 
## 🚀 Features
 
- Lectura y parseo de archivos de log en texto plano
- Clasificación automática de eventos por tipo: `INFO`, `WARNING`, `ERROR`, `CRITICAL`
- Conteo de ocurrencias por categoría
- Generación de reporte resumen en `output/reporte.txt`
- Script de ejecución único (`ejecutar.py`) pensado para integrarse con el Programador de Tareas de Windows
## 🛠️ Tech Stack
 
- Python 3 (sin librerías externas — solo `os` de la librería estándar)
- Procesamiento de texto con manejo de archivos nativo de Python
## 📁 Estructura del proyecto
 
```
automatizacion-logs-python/
├── logs/
│   └── logs_ejemplo.txt        # Archivo de logs de entrada
├── output/
│   └── reporte.txt             # Reporte generado automáticamente
├── src/
│   ├── lector_logs.py          # Lee y muestra el contenido del log
│   ├── analizador_logs.py      # Clasifica y cuenta eventos por tipo
│   ├── generar_reportes.py     # Genera el reporte final en output/
│   └── ejecutar.py             # Punto de entrada para automatización
└── README.md
```
 
## ⚙️ Cómo ejecutarlo
 
```bash
# 1. Clonar el repositorio
git clone https://github.com/anherrerac/automatizacion-logs-python.git
cd automatizacion-logs-python
 
# 2. Ejecutar el generador de reportes
python src/generar_reportes.py
```
 
Esto leerá `logs/logs_ejemplo.txt` y generará el resumen en `output/reporte.txt`.
 
### Ejemplo de entrada (`logs/logs_ejemplo.txt`)
 
```
2024-11-01 10:25:30 INFO Usuario andres inició sesión
2024-11-01 10:26:10 WARNING Intento fallido de login para usuario juan
2024-11-01 10:26:11 ERROR No se pudo conectar a la base de datos
2024-11-01 10:28:12 CRITICAL Múltiples intentos fallidos de login desde IP 192.168.1.50
```
 
### Ejemplo de salida (`output/reporte.txt`)
 
```
REPORTE DE LOGS
--------------------
INFO: 3
WARNING: 2
ERROR: 3
CRITICAL: 1
```
 
## 🤖 Automatización con Programador de Tareas (Windows)
 
La idea es ejecutar `ejecutar.py` periódicamente con el **Programador de Tareas de Windows**, para que el reporte se regenere sin intervención manual:
 
1. Abrir el Programador de Tareas → Crear tarea básica
2. Acción: Iniciar un programa → seleccionar `python.exe`
3. Argumentos: ruta completa a `ejecutar.py`
4. Configurar la frecuencia deseada (diaria, cada hora, etc.)
## 🔭 Próximos pasos
 
- [ ] Conectar directamente con el Visor de Eventos de Windows usando `pywin32` (`win32evtlog`) en lugar de un archivo `.txt` estático
- [ ] Enviar el reporte por correo automáticamente (`smtplib`)
- [ ] Agregar filtros por rango de fechas
- [ ] Exportar el reporte también en formato CSV/JSON
## 👨‍💻 Autor
 
Andrés Herrera — [GitHub](https://github.com/anherrerac)
