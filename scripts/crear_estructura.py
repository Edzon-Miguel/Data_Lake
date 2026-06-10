from pathlib import Path

# Ruta base de la simulación local del Data Lake en Windows
BASE_PATH = Path(r"C:\DataLakeSim")

# Definición de las carpetas obligatorias de la estructura
FOLDERS = [
    BASE_PATH / "00_landing",
    BASE_PATH / "datalake" / "raw" / "csv",
    BASE_PATH / "datalake" / "raw" / "excel",
    BASE_PATH / "datalake" / "raw" / "json",
    BASE_PATH / "datalake" / "silver_clean",
    BASE_PATH / "datalake" / "gold",
    BASE_PATH / "datalake" / "rejected",
    BASE_PATH / "scripts",
    BASE_PATH / "logs",
    BASE_PATH / "evidencias",
]


def crear_carpeta(path: Path) -> None:
    """Crear una carpeta si no existe y manejar errores."""
    try:
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            print(f"Carpeta creada: {path}")
        else:
            print(f"Carpeta ya existe: {path}")
    except Exception as error:
        print(f"Error al crear carpeta {path}: {error}")
        raise


def main() -> None:
    """Crear la estructura completa del Data Lake local."""
    print("Iniciando creación de estructura de Data Lake en C:\DataLakeSim...")
    for carpeta in FOLDERS:
        crear_carpeta(carpeta)
    print("Estructura de Data Lake creada correctamente.")


if __name__ == "__main__":
    main()
