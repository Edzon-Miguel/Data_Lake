import re
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

BASE_PATH = Path(r"C:\DataLakeSim")
RAW_CSV_PATH = BASE_PATH / "datalake" / "raw" / "csv"
RAW_EXCEL_PATH = BASE_PATH / "datalake" / "raw" / "excel"
RAW_JSON_PATH = BASE_PATH / "datalake" / "raw" / "json"
SILVER_PATH = BASE_PATH / "datalake" / "silver_clean"
REJECTED_PATH = BASE_PATH / "datalake" / "rejected"
LOG_FILE = BASE_PATH / "logs" / "datalake_log.txt"

SOURCE_FOLDERS = [RAW_CSV_PATH, RAW_EXCEL_PATH, RAW_JSON_PATH]


def format_log_line(level: str, proceso: str, archivo: str, detalle: str) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"{timestamp} | {level} | {proceso} | {archivo} | {detalle}\n"


def asegurar_directorios() -> None:
    for path in [SILVER_PATH, REJECTED_PATH, LOG_FILE.parent]:
        path.mkdir(parents=True, exist_ok=True)


def normalizar_columna(nombre: str) -> str:
    nombre_limpio = nombre.strip().lower()
    nombre_limpio = re.sub(r"\s+", "_", nombre_limpio)
    nombre_limpio = re.sub(r"[^a-z0-9_]+", "", nombre_limpio)
    return nombre_limpio


def limpiar_valor(valor):
    if isinstance(valor, str):
        valor = valor.strip()
        valor = re.sub(r"[^\w\s]+", "", valor)
        if valor == "":
            return np.nan
        return valor
    return valor


def leer_archivo(ruta: Path) -> pd.DataFrame:
    extension = ruta.suffix.lower()
    if extension == ".csv":
        return pd.read_csv(ruta, dtype=str, keep_default_na=True, na_values=["", "NA", "NULL"] )
    if extension in [".xls", ".xlsx"]:
        return pd.read_excel(ruta, dtype=str)
    if extension == ".json":
        try:
            return pd.read_json(ruta, orient="records")
        except ValueError:
            return pd.read_json(ruta, orient="records", lines=True)
    raise ValueError("Formato de archivo no compatible para limpieza")


def procesar_dataframe(df: pd.DataFrame) -> tuple[pd.DataFrame, int, int, int, int, int]:
    filas_originales = len(df)
    df = df.copy()

    df.columns = [normalizar_columna(str(col)) for col in df.columns]
    if df.shape[1] == 0:
        raise ValueError("Estructura m\u00ednima inv\u00e1lida: no se detectaron columnas")

    for columna in df.columns:
        df[columna] = df[columna].apply(limpiar_valor)

    filas_vacias = filas_originales - len(df.dropna(how="all"))
    df = df.dropna(how="all")

    duplicados_eliminados = len(df) - len(df.drop_duplicates())
    df = df.drop_duplicates()

    nulos_antes = int(df.isna().sum().sum())
    for columna in df.columns:
        if df[columna].dtype == object:
            df[columna] = df[columna].fillna("SIN_DATO")
        else:
            df[columna] = df[columna].fillna(0)

    return df, filas_originales, len(df), duplicados_eliminados, filas_vacias, nulos_antes


def mover_a_rejected(ruta: Path, mensaje: str) -> None:
    destino = REJECTED_PATH / ruta.name
    if destino.exists():
        sufijo = datetime.now().strftime("%Y%m%d_%H%M%S")
        destino = REJECTED_PATH / f"{ruta.stem}_{sufijo}{ruta.suffix}"
    ruta.replace(destino)
    LOG_FILE.write_text(LOG_FILE.read_text() + format_log_line("ERROR", "LIMPIEZA_RAW", ruta.name, mensaje), encoding="utf-8") if LOG_FILE.exists() else LOG_FILE.write_text(format_log_line("ERROR", "LIMPIEZA_RAW", ruta.name, mensaje), encoding="utf-8")


def procesar_archivo(ruta: Path) -> None:
    try:
        df = leer_archivo(ruta)
        df_limpio, filas_originales, filas_finales, duplicados_eliminados, filas_vacias_eliminadas, nulos_corregidos = procesar_dataframe(df)

        if df_limpio.shape[1] == 0:
            raise ValueError("El archivo no cumple con la estructura m\u00ednima de columnas")

        ruta_salida = SILVER_PATH / f"{ruta.stem}_limpio.csv"
        df_limpio.to_csv(ruta_salida, index=False, encoding="utf-8")

        detalle = (
            f"Filas originales: {filas_originales}, Filas finales: {filas_finales}, "
            f"Duplicados eliminados: {duplicados_eliminados}, Filas vac\u00edas eliminadas: {filas_vacias_eliminadas}, "
            f"Nulos corregidos: {nulos_corregidos}"
        )
        LOG_FILE.write_text(LOG_FILE.read_text() + format_log_line("INFO", "LIMPIEZA_RAW", ruta.name, detalle), encoding="utf-8") if LOG_FILE.exists() else LOG_FILE.write_text(format_log_line("INFO", "LIMPIEZA_RAW", ruta.name, detalle), encoding="utf-8")
        print(f"Limpieza completada: {ruta.name}")
    except Exception as error:
        mensaje = f"Error de limpieza: {error}"
        mover_a_rejected(ruta, mensaje)
        print(f"Archivo rechazado: {ruta.name} - {error}")


def main() -> None:
    asegurar_directorios()
    for carpeta in SOURCE_FOLDERS:
        if carpeta.exists():
            for archivo in carpeta.iterdir():
                if archivo.is_file():
                    procesar_archivo(archivo)


if __name__ == "__main__":
    main()
