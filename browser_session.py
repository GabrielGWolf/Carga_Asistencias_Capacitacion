import os
from pathlib import Path

from tkinter import messagebox
from playwright.sync_api import sync_playwright

from utils import guardar_reporte_csv  # por si lo necesitás más adelante
from config import (
    BASE_URL_INSCRIPTOS,
)


# Estado global de Playwright / Chrome persistente
playwright_instance = None
contexto_persistente = None
pagina_actual = None


def buscar_chrome_windows():
    rutas = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    ]

    for ruta in rutas:
        if os.path.exists(ruta):
            return ruta

    return None


def obtener_carpeta_perfil():
    carpeta = Path("perfil_chrome_playwright")
    carpeta.mkdir(exist_ok=True)
    return str(carpeta.resolve())


def iniciar_sesion_persistente(
    playwright_instancia_actual,
    contexto_actual,
    pagina_actual_existente,
    escribir_log,
):
    """
    Garantiza una sesión persistente de Chrome abierta y devuelve:
    (playwright_instance, contexto_persistente, pagina_actual, ok: bool)
    """
    global playwright_instance, contexto_persistente, pagina_actual

    # Reutilizar referencias si ya hay algo abierto
    if contexto_actual is not None:
        playwright_instance = playwright_instancia_actual
        contexto_persistente = contexto_actual
        pagina_actual = pagina_actual_existente or (
            contexto_persistente.pages[0] if contexto_persistente.pages else None
        )

        escribir_log("La sesión persistente ya está abierta.")
        return playwright_instance, contexto_persistente, pagina_actual, True

    ruta_chrome = buscar_chrome_windows()
    if not ruta_chrome:
        messagebox.showerror(
            "Chrome no encontrado",
            "No se encontró Google Chrome instalado en esta PC.\n\n"
            "Esta app necesita Google Chrome para funcionar.",
        )
        return None, None, None, False

    try:
        playwright_instance = sync_playwright().start()

        contexto_persistente = playwright_instance.chromium.launch_persistent_context(
            user_data_dir=obtener_carpeta_perfil(),
            headless=False,
            executable_path=ruta_chrome,
            args=["--start-maximized"],
            no_viewport=True,
        )

        if contexto_persistente.pages:
            pagina_actual = contexto_persistente.pages[0]
        else:
            pagina_actual = contexto_persistente.new_page()

        escribir_log("Sesión persistente iniciada correctamente.")
        escribir_log(f"Ruta de Chrome: {ruta_chrome}")
        escribir_log(f"Perfil persistente: {obtener_carpeta_perfil()}")

        return playwright_instance, contexto_persistente, pagina_actual, True

    except Exception as e:
        playwright_instance = None
        contexto_persistente = None
        pagina_actual = None
        messagebox.showerror(
            "Error", f"No se pudo iniciar Chrome con sesión persistente.\n\n{e}"
        )
        escribir_log(f"ERROR AL INICIAR SESION PERSISTENTE: {e}")
        return None, None, None, False


def cerrar_sesion_persistente(
    playwright_instancia_actual,
    contexto_actual,
    pagina_actual_existente,
    escribir_log,
):
    """
    Cierra de forma segura el contexto persistente y Playwright.
    Devuelve (playwright_instance, contexto_persistente, pagina_actual) en None.
    """
    global playwright_instance, contexto_persistente, pagina_actual

    playwright_instance = playwright_instancia_actual
    contexto_persistente = contexto_actual
    pagina_actual = pagina_actual_existente

    try:
        if contexto_persistente is not None:
            contexto_persistente.close()
    except Exception as e:
        escribir_log(f"Advertencia al cerrar contexto: {e}")

    try:
        if playwright_instance is not None:
            playwright_instance.stop()
    except Exception as e:
        escribir_log(f"Advertencia al detener Playwright: {e}")

    contexto_persistente = None
    playwright_instance = None
    pagina_actual = None
    escribir_log("Sesión persistente cerrada.")

    return playwright_instance, contexto_persistente, pagina_actual