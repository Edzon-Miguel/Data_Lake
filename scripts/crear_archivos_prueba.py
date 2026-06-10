import json
from pathlib import Path

import pandas as pd

BASE_PATH = Path(r"C:\DataLakeSim")
LANDING_PATH = BASE_PATH / "00_landing"


def asegurar_directorio() -> None:
    LANDING_PATH.mkdir(parents=True, exist_ok=True)


def crear_csv_prueba() -> None:
    data_ventas = [
        {"factura": "  V001", "cliente": "Juan Perez", "monto": 150.0, "categoria": "Venta"},
        {"factura": "V002", "cliente": " Maria Lopez ", "monto": None, "categoria": "Venta"},
        {"factura": "V002", "cliente": "Maria Lopez", "monto": None, "categoria": "Venta"},
        {"factura": "V003", "cliente": "Carlos Ruiz", "monto": 200.0, "categoria": " Servicio"},
        {"factura": "", "cliente": "", "monto": None, "categoria": ""},
    ]
    df_ventas = pd.DataFrame(data_ventas)
    df_ventas.to_csv(LANDING_PATH / "ventas.csv", index=False, encoding="utf-8")


def crear_excel_prueba() -> None:
    data_clientes = [
        {"cliente_id": " C001", "nombre": "Ana Gomez", "email": "ana.gomez@mail.com", "telefono": None},
        {"cliente_id": "C002", "nombre": "Pedro Martinez", "email": "", "telefono": "123456789"},
        {"cliente_id": "C002", "nombre": "Pedro Martinez", "email": "pedro@mail.com", "telefono": "123456789"},
        {"cliente_id": "C003", "nombre": None, "email": "luis@mail.com", "telefono": "  "},
        {"cliente_id": "", "nombre": "", "email": "", "telefono": ""},
    ]
    df_clientes = pd.DataFrame(data_clientes)
    df_clientes.to_excel(LANDING_PATH / "clientes.xlsx", index=False, engine="openpyxl")


def crear_json_prueba() -> None:
    productos = [
        {"producto_id": "P001", "nombre": "Camisa ", "precio": 29.99, "stock": 10},
        {"producto_id": "P002", "nombre": "Pantalon", "precio": None, "stock": 5},
        {"producto_id": "P002", "nombre": "Pantalon", "precio": None, "stock": 5},
        {"producto_id": "P003", "nombre": "  Zapatos", "precio": 49.5, "stock": None},
        {"producto_id": "", "nombre": "", "precio": None, "stock": None},
    ]
    with open(LANDING_PATH / "productos.json", "w", encoding="utf-8") as archivo_json:
        json.dump(productos, archivo_json, ensure_ascii=False, indent=4)


def main() -> None:
    asegurar_directorio()
    crear_csv_prueba()
    crear_excel_prueba()
    crear_json_prueba()
    print(f"Archivos de prueba creados en: {LANDING_PATH}")


if __name__ == "__main__":
    main()
