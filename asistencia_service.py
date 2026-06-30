from datetime import datetime
from tkinter import messagebox

from browser_session import iniciar_sesion_persistente
from config import SELECTOR_BOTON_GRABAR, DEMORA_POST_CHECK_MS
from excel_utils import leer_asistencia_desde_excel
from utils import guardar_reporte_csv, limpiar_texto, normalizar_dni


def determinar_modo_asistencia(registros_asistencia):
    activos = [r for r in registros_asistencia if r["asistencia"] in ("p", "a")]
    presentes = [r for r in activos if r["asistencia"] == "p"]
    ausentes = [r for r in activos if r["asistencia"] == "a"]

    if len(presentes) >= len(ausentes):
        return "Presente", presentes, "p"
    else:
        return "Ausente", ausentes, "a"


def seleccionar_modo_global_asistencia(page, texto_objetivo):
    selectores_candidatos = [
        "select",
        "select[name*='asistencia']",
        "select[id*='asistencia']",
    ]

    ultimo_error = None

    for selector in selectores_candidatos:
        try:
            selects = page.locator(selector)
            cantidad = selects.count()

            for i in range(cantidad):
                sel = selects.nth(i)
                opciones = sel.locator("option").all_text_contents()
                opciones_norm = [limpiar_texto(x).lower() for x in opciones]

                if "presente" in opciones_norm and "ausente" in opciones_norm:
                    sel.select_option(label=texto_objetivo)
                    return selector
        except Exception as e:
            ultimo_error = e

    if ultimo_error:
        raise ultimo_error

    raise RuntimeError("No se pudo localizar el selector global de asistencia.")


def buscar_checkbox_por_dni(page, dni):
    dni = normalizar_dni(dni)

    estrategias = [
        lambda: page.get_by_role("row").filter(has_text=dni).get_by_role("checkbox").first,
        lambda: page.locator("tr").filter(has_text=dni).locator("input[type='checkbox']").first,
        lambda: page.locator(f'tr:has-text("{dni}")').locator("input[type='checkbox']").first,
    ]

    ultimo_error = None

    for estrategia in estrategias:
        try:
            locator = estrategia()
            if locator.count() > 0:
                return locator
        except Exception as e:
            ultimo_error = e

    if ultimo_error:
        raise ultimo_error

    return None


def ejecutar_carga_asistencia(
    ventana,
    escribir_log,
    archivo_excel,
    id_encuentro,
    url_asistencia,
    playwright_instance,
    contexto_persistente,
    pagina_actual,
):
    try:
        playwright_instance, contexto_persistente, pagina_actual, ok = iniciar_sesion_persistente(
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
        nombre_columna_encuentro, registros = leer_asistencia_desde_excel(
            archivo_excel,
            id_encuentro
        )

        registros_activos = [r for r in registros if r["asistencia"] in ("p", "a")]
        if not registros_activos:
            messagebox.showwarning(
                "Atención",
                f"No hay registros con 'p' o 'a' en la columna {nombre_columna_encuentro}."
            )
            return playwright_instance, contexto_persistente, pagina_actual, False

        modo_global, registros_a_tildar, valor_objetivo = determinar_modo_asistencia(registros)

        escribir_log("")
        escribir_log("Iniciando automatización de asistencia...")
        escribir_log(f"ID de encuentro: {id_encuentro}")
        escribir_log(f"Columna utilizada: {nombre_columna_encuentro}")
        escribir_log(f"URL asistencia: {url_asistencia}")
        escribir_log(f"Total con asistencia definida: {len(registros_activos)}")
        escribir_log(f"Modo global seleccionado: {modo_global}")
        escribir_log(f"Valor que se tildará manualmente: {valor_objetivo}")
        escribir_log(f"Cantidad de filas a tildar: {len(registros_a_tildar)}")

        pagina_actual.goto(url_asistencia)
        pagina_actual.wait_for_timeout(1000)

        messagebox.showinfo(
            "Verificación previa",
            "Se abrirá o reutilizará la sesión actual de Chrome en la pantalla de asistencia.\n\n"
            "Verificá que el encuentro sea correcto.\n"
            "Cuando esté todo listo, presioná Aceptar para continuar."
        )

        pagina_actual.wait_for_timeout(1000)
        selector_usado = seleccionar_modo_global_asistencia(pagina_actual, modo_global)
        escribir_log(f"Selector global configurado en '{modo_global}' usando: {selector_usado}")
        pagina_actual.wait_for_timeout(500)

        resultados = []
        total = len(registros_a_tildar)

        for i, item in enumerate(registros_a_tildar, start=1):
            ventana.update()

            dni = item["dni"]
            nombre = item["nombre"]

            try:
                checkbox = buscar_checkbox_por_dni(pagina_actual, dni)

                if checkbox is None:
                    raise RuntimeError("No se encontró la fila o checkbox para ese DNI.")

                checkbox.set_checked(True)
                pagina_actual.wait_for_timeout(DEMORA_POST_CHECK_MS)

                resultados.append({
                    "fila_excel": item["fila_excel"],
                    "dni": dni,
                    "nombre": nombre,
                    "asistencia_excel": item["asistencia"],
                    "modo_global": modo_global,
                    "estado": "OK",
                    "detalle": "",
                    "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })

                escribir_log(
                    f"[ASISTENCIA {i}/{total}] OK - DNI {dni} - {nombre} - valor {item['asistencia']}"
                )

            except Exception as e:
                resultados.append({
                    "fila_excel": item["fila_excel"],
                    "dni": dni,
                    "nombre": nombre,
                    "asistencia_excel": item["asistencia"],
                    "modo_global": modo_global,
                    "estado": "ERROR",
                    "detalle": str(e),
                    "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })

                escribir_log(f"[ASISTENCIA {i}/{total}] ERROR - DNI {dni} - {e}")

        confirmar_grabar = messagebox.askyesno(
            "Confirmar grabación",
            "Se completó el marcado en pantalla.\n\n"
            "¿Querés presionar GRABAR automáticamente ahora?"
        )

        if confirmar_grabar:
            pagina_actual.locator(SELECTOR_BOTON_GRABAR).first.click()
            escribir_log("Se presionó el botón Grabar.")
            pagina_actual.wait_for_timeout(1000)
        else:
            escribir_log("No se presionó Grabar automáticamente. Quedó pendiente acción manual.")

        archivo_reporte = guardar_reporte_csv(
            resultados,
            prefijo=f"reporte_asistencia_{id_encuentro}"
        )

        ok_carga = sum(1 for r in resultados if r["estado"] == "OK")
        error_carga = sum(1 for r in resultados if r["estado"] == "ERROR")

        escribir_log("")
        escribir_log("Proceso de asistencia finalizado.")
        escribir_log(f"OK: {ok_carga} | ERROR: {error_carga}")
        escribir_log(f"Reporte generado: {archivo_reporte}")

        messagebox.showinfo(
            "Carga de asistencia finalizada",
            f"Proceso terminado.\n\n"
            f"OK: {ok_carga}\n"
            f"ERROR: {error_carga}\n\n"
            f"Reporte:\n{archivo_reporte}\n\n"
            f"La sesión de Chrome quedó abierta para seguir trabajando."
        )

        return playwright_instance, contexto_persistente, pagina_actual, True

    except Exception as e:
        messagebox.showerror("Error en asistencia", str(e))
        escribir_log(f"ERROR EN AUTOMATIZACION ASISTENCIA: {e}")
        return playwright_instance, contexto_persistente, pagina_actual, False