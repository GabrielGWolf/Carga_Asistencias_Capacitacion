import openpyxl

from config import HOJA_OFICIAL, COLUMNAS_ESPERADAS
from utils import limpiar_texto, normalizar_dni


def obtener_nombre_columna_encuentro(id_encuentro):
    return f"ENCUENTRO_{id_encuentro}"


def leer_registros_desde_excel(ruta_excel):
    wb = openpyxl.load_workbook(ruta_excel, data_only=True)

    if HOJA_OFICIAL not in wb.sheetnames:
        raise ValueError(f"El archivo no contiene la hoja oficial '{HOJA_OFICIAL}'.")

    hoja = wb[HOJA_OFICIAL]
    encabezados = [limpiar_texto(celda.value) for celda in hoja[1]]

    if "DNI" not in encabezados:
        raise ValueError("El archivo no contiene la columna obligatoria 'DNI' en la fila 1.")

    faltantes = [col for col in COLUMNAS_ESPERADAS if col not in encabezados]

    indice_dni = encabezados.index("DNI")
    indice_nombre = encabezados.index("APELLIDO Y NOMBRE") if "APELLIDO Y NOMBRE" in encabezados else None
    indice_correo = encabezados.index("CORREO ELECTRONICO") if "CORREO ELECTRONICO" in encabezados else None
    indice_obs = encabezados.index("OBSERVACIONES") if "OBSERVACIONES" in encabezados else None

    registros = []

    for numero_fila, fila in enumerate(hoja.iter_rows(min_row=2, values_only=True), start=2):
        if fila is None:
            continue

        dni = limpiar_texto(fila[indice_dni]) if len(fila) > indice_dni else ""
        dni = normalizar_dni(dni)

        if not dni:
            continue

        nombre = limpiar_texto(fila[indice_nombre]) if indice_nombre is not None and len(fila) > indice_nombre else ""
        correo = limpiar_texto(fila[indice_correo]) if indice_correo is not None and len(fila) > indice_correo else ""
        observaciones = limpiar_texto(fila[indice_obs]) if indice_obs is not None and len(fila) > indice_obs else ""

        registros.append({
            "fila_excel": numero_fila,
            "dni": dni,
            "nombre": nombre,
            "correo": correo,
            "observaciones": observaciones
        })

    return encabezados, faltantes, registros


def leer_asistencia_desde_excel(ruta_excel, id_encuentro):
    wb = openpyxl.load_workbook(ruta_excel, data_only=True)

    if HOJA_OFICIAL not in wb.sheetnames:
        raise ValueError(f"El archivo no contiene la hoja oficial '{HOJA_OFICIAL}'.")

    hoja = wb[HOJA_OFICIAL]
    encabezados = [limpiar_texto(celda.value) for celda in hoja[1]]

    if "DNI" not in encabezados:
        raise ValueError("El archivo no contiene la columna obligatoria 'DNI' en la fila 1.")

    nombre_columna_encuentro = obtener_nombre_columna_encuentro(id_encuentro)

    if nombre_columna_encuentro not in encabezados:
        raise ValueError(
            f"No se encontró la columna '{nombre_columna_encuentro}' en la fila 1."
        )

    indice_dni = encabezados.index("DNI")
    indice_nombre = encabezados.index("APELLIDO Y NOMBRE") if "APELLIDO Y NOMBRE" in encabezados else None
    indice_obs = encabezados.index("OBSERVACIONES") if "OBSERVACIONES" in encabezados else None
    indice_encuentro = encabezados.index(nombre_columna_encuentro)

    registros = []

    for numero_fila, fila in enumerate(hoja.iter_rows(min_row=2, values_only=True), start=2):
        if fila is None:
            continue

        dni = limpiar_texto(fila[indice_dni]) if len(fila) > indice_dni else ""
        dni = normalizar_dni(dni)

        if not dni:
            continue

        nombre = limpiar_texto(fila[indice_nombre]) if indice_nombre is not None and len(fila) > indice_nombre else ""
        observaciones = limpiar_texto(fila[indice_obs]) if indice_obs is not None and len(fila) > indice_obs else ""
        valor_asistencia = limpiar_texto(fila[indice_encuentro]) if len(fila) > indice_encuentro else ""
        valor_asistencia = valor_asistencia.lower()

        if valor_asistencia not in ["p", "a", ""]:
            raise ValueError(
                f"Valor inválido en fila {numero_fila}, columna '{nombre_columna_encuentro}': '{valor_asistencia}'. "
                f"Solo se permiten 'p', 'a' o vacío."
            )

        registros.append({
            "fila_excel": numero_fila,
            "dni": dni,
            "nombre": nombre,
            "observaciones": observaciones,
            "asistencia": valor_asistencia
        })

    return nombre_columna_encuentro, registros