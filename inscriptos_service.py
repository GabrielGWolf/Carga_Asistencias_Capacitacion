from datetime import datetime
from tkinter import messagebox

from config import (
    SELECTOR_CAMPO_DNI,
    SELECTOR_OPCION_AUTOCOMPLETE,
    SELECTOR_BOTON_AGREGAR,
    ESPERA_AUTOCOMPLETE_MS,
    DEMORA_ESCRITURA_MS,
    DEMORA_POST_AGREGAR_MS,
)
from browser_session import iniciar_sesion_persistente
from utils import guardar_reporte_csv


def ejecutar_carga_inscriptos(
    ventana,
    escribir_log,
    codigo_capacitacion,
    url_sistema,
    registros_a_procesar,
    modo_prueba,
    playwright_instance,
    contexto_persistente,
    pagina_actual,
):
    """
    Servicio que realiza toda la automatización de carga de inscriptos.
    No toca botones ni globals de la UI; solo usa lo que se le pasa.
    """
    # Asegurar sesión persistente de Chrome
    try:
        (
            playwright_instance,
            contexto_persistente,
            pagina_actual,
            ok,
        ) = iniciar_sesion_persistente(
            playwright_instance,
            contexto_persistente,
            pagina_actual,
            escribir_log,
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))
        escribir_log(f"ERROR AL INICIAR SESION PERSISTENTE: {e}")
        return playwright_instance, contexto_persistente, pagina_actual, False

    if not ok:
        return playwright_instance, contexto_persistente, pagina_actual, False

    try:
        escribir_log("")
        escribir_log("Iniciando automatización de inscriptos...")
        escribir_log(f"Código de capacitación: {codigo_capacitacion}")
        escribir_log(f"Dirección utilizada: {url_sistema}")
        escribir_log(
            f"Total a procesar en esta ejecución: {len(registros_a_procesar)}"
        )

        if modo_prueba:
            escribir_log("Modo prueba activado.")

        # Navegar al sistema
        pagina_actual.goto(url_sistema)

        # Ventana previa para que el usuario loguee si hace falta
        messagebox.showinfo(
            "Verificación previa",
            "Se abrirá o reutilizará la sesión de Chrome.\n\n"
            "Si el sistema requiere login, hacelo ahora.\n"
            "Cuando esté todo listo, presioná Aceptar para comenzar la carga.",
        )

        resultados = []
        total = len(registros_a_procesar)

        for i, item in enumerate(registros_a_procesar, start=1):
            ventana.update()

            dni = item["dni"]
            nombre = item["nombre"]
            fila_excel = item["fila_excel"]

            try:
                # Limpiar y escribir DNI
                pagina_actual.click(SELECTOR_CAMPO_DNI)
                pagina_actual.fill(SELECTOR_CAMPO_DNI, "")
                pagina_actual.type(
                    SELECTOR_CAMPO_DNI, dni, delay=DEMORA_ESCRITURA_MS
                )

                # Esperar y seleccionar la opción del autocomplete
                pagina_actual.wait_for_selector(
                    SELECTOR_OPCION_AUTOCOMPLETE,
                    timeout=ESPERA_AUTOCOMPLETE_MS,
                )
                pagina_actual.click(SELECTOR_OPCION_AUTOCOMPLETE)

                # Click en Agregar
                pagina_actual.click(SELECTOR_BOTON_AGREGAR)
                pagina_actual.wait_for_timeout(DEMORA_POST_AGREGAR_MS)

                resultados.append(
                    {
                        "fila_excel": fila_excel,
                        "dni": dni,
                        "nombre": nombre,
                        "estado": "OK",
                        "detalle": "",
                        "fecha_hora": datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                    }
                )

                escribir_log(f"[INSCRIPTOS {i}/{total}] OK - DNI {dni} - {nombre}")

            except Exception as e:
                resultados.append(
                    {
                        "fila_excel": fila_excel,
                        "dni": dni,
                        "nombre": nombre,
                        "estado": "ERROR",
                        "detalle": str(e),
                        "fecha_hora": datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                    }
                )

                escribir_log(
                    f"[INSCRIPTOS {i}/{total}] ERROR - DNI {dni} - {e}"
                )

        # Guardar reporte
        archivo_reporte = guardar_reporte_csv(
            resultados, prefijo="reporte_inscriptos"
        )

        ok_carga = sum(1 for r in resultados if r["estado"] == "OK")
        error_carga = sum(1 for r in resultados if r["estado"] == "ERROR")

        escribir_log("")
        escribir_log("Proceso de inscriptos finalizado.")
        escribir_log(f"OK: {ok_carga} | ERROR: {error_carga}")
        escribir_log(f"Reporte generado: {archivo_reporte}")

        messagebox.showinfo(
            "Carga de inscriptos finalizada",
            f"Proceso terminado.\n\n"
            f"OK: {ok_carga}\n"
            f"ERROR: {error_carga}\n\n"
            f"Reporte:\n{archivo_reporte}\n\n"
            f"La sesión de Chrome quedó abierta para seguir trabajando.",
        )

        return playwright_instance, contexto_persistente, pagina_actual, True

    except Exception as e:
        messagebox.showerror("Error en automatización", str(e))
        escribir_log(f"ERROR EN AUTOMATIZACION INSCRIPTOS: {e}")
        return playwright_instance, contexto_persistente, pagina_actual, False