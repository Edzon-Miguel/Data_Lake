import shutil
from datetime import datetime
from pathlib import Path

BASE_PATH = Path(r"C:\DataLakeSim")
LANDING_PATH = BASE_PATH / "00_landing"
RAW_CSV_PATH = BASE_PATH / "datalake" / "raw" / "csv"
RAW_EXCEL_PATH = BASE_PATH / "datalake" / "raw" / "excel"
RAW_JSON_PATH = BASE_PATH / "datalake" / "raw" / "json"
REJECTED_PATH = BASE_PATH / "datalake" / "rejected"
LOG_FILE = BASE_PATH / "logs" / "datalake_log.txt"

ALLOWED_EXTENSIONS = {
    ".csv": RAW_CSV_PATH,
    ".xlsx": RAW_EXCEL_PATH,
    ".xls": RAW_EXCEL_PATH,
    ".json": RAW_JSON_PATH,
}


def format_log_line(level: str, proceso: str, archivo: str, accion: str, estado: str, detalle: str) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"{timestamp} | {level} | {proceso} | {archivo} | {accion} | {estado} | {detalle}\n"


def asegurar_directorios() -> None:
    for path in [LANDING_PATH, RAW_CSV_PATH, RAW_EXCEL_PATH, RAW_JSON_PATH, REJECTED_PATH, LOG_FILE.parent]:
        path.mkdir(parents=True, exist_ok=True)


def generar_nombre_destino(destino_dir: Path, archivo: Path) -> Path:
    nombre_base = archivo.stem
    extension = archivo.suffix
    destino = destino_dir / f"{nombre_base}{extension}"
    if destino.exists():
        sufijo = datetime.now().strftime("%Y%m%d_%H%M%S")
        destino = destino_dir / f"{nombre_base}_{sufijo}{extension}"
        contador = 1
        while destino.exists():
            destino = destino_dir / f"{nombre_base}_{sufijo}_{contador}{extension}"
            contador += 1
    return destino


def mover_archivo(origen: Path) -> None:
    extension = origen.suffix.lower()
    if extension in ALLOWED_EXTENSIONS:
        destino_dir = ALLOWED_EXTENSIONS[extension]
        accion = f"Movido a {destino_dir.relative_to(BASE_PATH)}"
        estado = "EXITO"
        detalle = "Archivo clasificado correctamente"
    else:
        destino_dir = REJECTED_PATH
        accion = "Movido a rejected"
        estado = "ERROR"
        detalle = "Extensi\u00f3n no permitida"

    destino = generar_nombre_destino(destino_dir, origen)
    shutil.move(str(origen), str(destino))
    log_line = format_log_line(
        "INFO" if estado == "EXITO" else "ERROR",
        "INGESTA_RAW",
        origen.name,
        accion,
        estado,
        detalle,
    )
    LOG_FILE.write_text(LOG_FILE.read_text() + log_line, encoding="utf-8") if LOG_FILE.exists() else LOG_FILE.write_text(log_line, encoding="utf-8")


def procesar_landing() -> None:
    if not LANDING_PATH.exists():
        raise FileNotFoundError(f"La carpeta de aterrizaje no existe: {LANDING_PATH}")
    archivos = [item for item in LANDING_PATH.iterdir() if item.is_file()]
    if not archivos:
        print("No se encontraron archivos en 00_landing.")
        return

    for archivo in archivos:
        try:
            mover_archivo(archivo)
            print(f"Procesado: {archivo.name}")
        except Exception as error:
            log_line = format_log_line(
                "ERROR",
                "INGESTA_RAW",
                archivo.name,
                "Intento de mover archivo",
                "ERROR",
                f"Error durante la ingesta: {error}",
            )
            LOG_FILE.write_text(LOG_FILE.read_text() + log_line, encoding="utf-8") if LOG_FILE.exists() else LOG_FILE.write_text(log_line, encoding="utf-8")
            print(f"Error con archivo {archivo.name}: {error}")


def main() -> None:
    asegurar_directorios()
    procesar_landing()


if __name__ == "__main__":
    main()
