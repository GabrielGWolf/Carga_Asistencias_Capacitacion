import csv
import re
import os
from pathlib import Path
from datetime import datetime


# =========================
# FUNCIONES DE TEXTO / DNI
# =========================

def limpiar_texto(valor):
    """
    Devuelve el valor como string sin espacios al inicio/fin.
    Si viene None, devuelve cadena vacía.
    """
    if valor is None:
        return ""
    return str(valor).strip()


def normalizar_dni(valor):
    """
    Deja solo dígitos en el DNI (elimina puntos, guiones, etc.).
    """
    texto = limpiar_texto(valor)
    return re.sub(r"\D", "", texto)


def extraer_codigo_desde_nombre_archivo(ruta):
    """
    Busca el último grupo de dígitos en el nombre del archivo
    y lo devuelve como código de capacitación.
    Ej: 'CAP_2024_123.xlsx' -> '123'
    """
    nombre = Path(ruta).stem
    coincidencias = re.findall(r"\d+", nombre)
    if coincidencias:
        return coincidencias[-1]
    return ""


# =========================
# LOGS Y REPORTES
# =========================

def guardar_reporte_csv(resultados, prefijo="reporte"):
    """
    Guarda una lista de dicts en CSV (separado por ';') dentro de la
    carpeta 'salida', agregando timestamp al nombre de archivo.
    Devuelve la ruta completa como string.
    """
    carpeta = Path("salida")
    carpeta.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo = carpeta / f"{prefijo}_{timestamp}.csv"

    campos = set()
    for item in resultados:
        campos.update(item.keys())

    fieldnames = list(campos) if campos else ["resultado"]

    with open(archivo, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        for item in resultados:
            writer.writerow(item)

    return str(archivo)