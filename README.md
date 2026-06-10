# Simulación Local de Data Lake en Windows

## 1. Descripción del Proyecto
Este proyecto implementa una simulación completa de un Data Lake local en Windows utilizando Python. Incluye creación de estructura de carpetas, ingesta automática de archivos, limpieza de datos, generación de logs y manejo de errores.

## 2. Arquitectura Data Lake
La arquitectura se basa en capas de datos:
- `00_landing`: carpeta inicial de ingesta.
- `datalake/raw`: datos originales clasificados por formato.
- `datalake/silver_clean`: datos limpios listos para consumo.
- `datalake/gold`: capa de datos refinados (lista para extensión futura).
- `datalake/rejected`: archivos no válidos o con errores.
- `logs`: registros de ingesta y limpieza.
- `evidencias`: carpeta para almacenar capturas o evidencia de ejecución.

## 3. Estructura de Carpetas
La estructura obligatoria creada automáticamente es:

```
C:\DataLakeSim├── 00_landing
├── datalake
│   ├── raw
│   │   ├── csv
│   │   ├── excel
│   │   └── json
│   ├── silver_clean
│   ├── gold
│   └── rejected
├── scripts
├── logs
├── evidencias
└── README.md
```

## 4. Descripción de Capas
- `00_landing`: recibe archivos de origen antes de clasificar.
- `datalake/raw/csv`: archivos CSV clasificados.
- `datalake/raw/excel`: archivos Excel clasificados.
- `datalake/raw/json`: archivos JSON clasificados.
- `datalake/silver_clean`: archivos transformados y limpiados en formato CSV.
- `datalake/gold`: espacio para datos analíticos refinados.
- `datalake/rejected`: archivos rechazados por formato o error.
- `logs`: registro de procesos con formato estructurado.
- `evidencias`: evidencia de ejecución y resultados.

## 5. Explicación de Scripts
- `scripts/crear_estructura.py`: crea la estructura completa del Data Lake en `C:\DataLakeSim`.
- `scripts/crear_archivos_prueba.py`: genera archivos de prueba con duplicados, nulos, espacios y datos inconsistentes.
- `scripts/ingestar_archivos.py`: clasifica y mueve archivos de `00_landing` a `datalake/raw` y gestiona archivos inválidos.
- `scripts/limpiar_datos.py`: limpia datos de `datalake/raw`, corrige nulos, elimina duplicados y genera CSV limpios en `silver_clean`.

## 6. Flujo del Proceso
1. Ejecutar `crear_estructura.py` para construir la estructura inicial.
2. Ejecutar `crear_archivos_prueba.py` para generar archivos de prueba en `00_landing`.
3. Ejecutar `ingestar_archivos.py` para clasificar los archivos automáticamente.
4. Ejecutar `limpiar_datos.py` para procesar y limpiar los archivos de raw.
5. Revisar `C:\DataLakeSim\logs\datalake_log.txt` para verificar ingesta y limpieza.

## 7. Instalación
1. Abrir PowerShell o CMD en Windows.
2. Navegar a la carpeta del proyecto.
3. Crear un entorno virtual (opcional):

```powershell
python -m venv .venv
.\.venv\Scriptsctivate
```

4. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

## 8. Librerías Utilizadas
- `pandas`
- `numpy`
- `openpyxl`
- `xlrd`
- `pathlib`
- `shutil`
- `datetime`
- `json`
- `re`

## 9. Ejecución
1. Crear la estructura:

```powershell
python scripts\crear_estructura.py
```

2. Generar datos de prueba:

```powershell
python scripts\crear_archivos_prueba.py
```

3. Ingestar archivos:

```powershell
python scripts\ingestar_archivos.py
```

4. Limpiar datos:

```powershell
python scripts\limpiar_datos.py
```

## 10. Configuración de Windows Task Scheduler
### Tarea 1: INGESTA_RAW
- Nombre de la tarea: `INGESTA_RAW`
- Frecuencia: cada 5 minutos
- Programa/script: `python.exe`
- Argumentos: `C:\DataLakeSim\scripts\ingestar_archivos.py`
- Carpeta de inicio: `C:\DataLakeSim\scripts`

### Tarea 2: LIMPIEZA_RAW
- Nombre de la tarea: `LIMPIEZA_RAW`
- Frecuencia: cada 10 minutos
- Programa/script: `python.exe`
- Argumentos: `C:\DataLakeSim\scripts\limpiar_datos.py`
- Carpeta de inicio: `C:\DataLakeSim\scripts`

### Pasos para crear cada tarea
1. Abrir el Programador de tareas (`taskschd.msc`).
2. Seleccionar `Crear tarea básica`.
3. Ingresar nombre y descripción.
4. Configurar el desencadenador con la frecuencia indicada.
5. Seleccionar `Iniciar un programa`.
6. Especificar `python.exe` y los argumentos correspondientes.
7. Guardar la tarea.
8. Verificar que los archivos se procesan en `C:\DataLakeSim`.

## 11. Evidencias Requeridas
- Captura de la estructura de carpetas generada.
- Captura del contenido de `00_landing` antes de la ingesta.
- Captura de `C:\DataLakeSim\datalakeaw` tras la ingesta.
- Captura de `C:\DataLakeSim\datalake\silver_clean` tras la limpieza.
- Captura de `C:\DataLakeSim\logs\datalake_log.txt`.

## 12. Manejo de Errores
- Todos los scripts usan manejo `try/except` para no detener el proceso.
- Los archivos inválidos o con error se mueven a `datalake/rejected`.
- Los errores se registran en `logs\datalake_log.txt`.
- Los procesos continúan con los siguientes archivos en caso de fallo.

## 13. Buenas Prácticas
- Uso de `pathlib` para rutas multiplataforma.
- Uso de funciones reutilizables y código modular.
- Registro de logs con formato estructurado.
- Eliminación de duplicados, filas vacías y normalización de columnas.
- No sobrescribir archivos existentes: se agrega timestamp cuando es necesario.
