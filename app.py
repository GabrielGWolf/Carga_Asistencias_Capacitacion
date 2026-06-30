import tkinter as tk
from tkinter import filedialog, messagebox

from utils import extraer_codigo_desde_nombre_archivo
from excel_utils import leer_registros_desde_excel, leer_asistencia_desde_excel
from browser_session import iniciar_sesion_persistente, cerrar_sesion_persistente
from config import HOJA_OFICIAL, BASE_URL_INSCRIPTOS, BASE_URL_ASISTENCIA
from inscriptos_service import ejecutar_carga_inscriptos
from asistencia_service import ejecutar_carga_asistencia
from theme import (
    aplicar_estilos,
    COLOR_FONDO,
    WINDOW_WIDTH,
    WINDOW_MIN_WIDTH,
    WINDOW_MIN_HEIGHT,
)
from ui_builders import (
    crear_header,
    crear_footer,
    crear_tabs_principales,
    crear_tab_inscriptos,
    crear_tab_asistencia,
    crear_tab_otras,
)


# =========================
# ESTADO GLOBAL
# =========================
archivo_excel = ""
registros_cargados = []
proceso_en_marcha = False

playwright_instance = None
contexto_persistente = None
pagina_actual = None

ventana = None
cuadro_texto = None
spin_limite = None
label_archivo = None
label_archivo_asistencia = None
btn_excel = None
btn_validar = None
btn_cargar = None
btn_validar_asistencia = None
btn_cargar_asistencia = None

codigo_var = None
url_final_var = None
encuentro_var = None
modo_prueba_var = None


# =========================
# FUNCIONES GENERALES
# =========================
def escribir_log(texto):
    cuadro_texto.insert(tk.END, texto + "\n")
    cuadro_texto.see(tk.END)
    ventana.update_idletasks()


def limpiar_log():
    cuadro_texto.delete("1.0", tk.END)


def actualizar_url_final(*args):
    codigo = codigo_var.get().strip()
    if codigo:
        url_final_var.set(BASE_URL_INSCRIPTOS + codigo)
    else:
        url_final_var.set("")


def obtener_codigo_capacitacion():
    codigo = codigo_var.get().strip()

    if not codigo:
        messagebox.showerror("Error", "Tenés que indicar el código de la capacitación.")
        return None

    if not codigo.isdigit():
        messagebox.showerror("Error", "El código de capacitación debe contener solo números.")
        return None

    return codigo


def obtener_url_inscriptos():
    codigo = obtener_codigo_capacitacion()
    if not codigo:
        return None
    return BASE_URL_INSCRIPTOS + codigo


def obtener_id_encuentro():
    encuentro = encuentro_var.get().strip()

    if not encuentro:
        messagebox.showerror("Error", "Tenés que indicar el ID del encuentro.")
        return None

    if not encuentro.isdigit():
        messagebox.showerror("Error", "El ID del encuentro debe contener solo números.")
        return None

    return encuentro


def obtener_url_asistencia():
    encuentro = obtener_id_encuentro()
    if not encuentro:
        return None
    return BASE_URL_ASISTENCIA + encuentro


def obtener_registros_a_procesar():
    if not registros_cargados:
        return []

    if modo_prueba_var.get():
        try:
            limite = int(spin_limite.get())
            if limite < 1:
                raise ValueError
        except Exception:
            messagebox.showerror(
                "Error",
                "La cantidad máxima para prueba debe ser un número mayor que 0."
            )
            return None

        return registros_cargados[:limite]

    return registros_cargados


# =========================
# CHROME / PLAYWRIGHT
# =========================
def abrir_sistema_para_login():
    global playwright_instance, contexto_persistente, pagina_actual

    if proceso_en_marcha:
        messagebox.showwarning("Proceso en curso", "Esperá a que termine el proceso actual.")
        return

    url_sistema = obtener_url_inscriptos()
    if not url_sistema:
        return

    try:
        playwright_instance, contexto_persistente, pagina_actual, ok = iniciar_sesion_persistente(
            playwright_instance,
            contexto_persistente,
            pagina_actual,
            escribir_log
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))
        escribir_log(f"ERROR AL INICIAR SESION PERSISTENTE: {e}")
        return

    if not ok:
        return

    try:
        pagina_actual.goto(url_sistema)
        escribir_log(f"Sistema abierto en: {url_sistema}")
        messagebox.showinfo(
            "Sesión del sistema",
            "Se abrió el sistema en Chrome.\n\n"
            "Podés iniciar sesión manualmente si hace falta.\n"
            "La sesión quedará reutilizable para inscriptos y asistencia."
        )
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir el sistema.\n\n{e}")
        escribir_log(f"ERROR AL ABRIR EL SISTEMA: {e}")


def cerrar_sesion_chrome_desde_boton():
    global playwright_instance, contexto_persistente, pagina_actual

    playwright_instance, contexto_persistente, pagina_actual = cerrar_sesion_persistente(
        playwright_instance,
        contexto_persistente,
        pagina_actual,
        escribir_log
    )


# =========================
# EXCEL - GENERAL
# =========================
def seleccionar_excel():
    global archivo_excel

    if proceso_en_marcha:
        messagebox.showwarning("Proceso en curso", "Esperá a que termine el proceso actual.")
        return

    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx *.xlsm")]
    )

    if ruta:
        archivo_excel = ruta
        label_archivo.config(text=f"Archivo seleccionado:\n{ruta}")
        label_archivo_asistencia.config(text=f"Archivo compartido para ambos procesos:\n{ruta}")

        codigo_detectado = extraer_codigo_desde_nombre_archivo(ruta)
        if codigo_detectado and not codigo_var.get().strip():
            codigo_var.set(codigo_detectado)

        escribir_log("Archivo seleccionado correctamente.")

        if codigo_detectado:
            escribir_log(f"Código detectado desde el nombre del archivo: {codigo_detectado}")
        else:
            escribir_log("No se pudo detectar automáticamente el código desde el nombre del archivo.")
    else:
        label_archivo.config(text="No se seleccionó ningún archivo")
        label_archivo_asistencia.config(
            text="No hay archivo seleccionado. Usá el selector de la pestaña Inscriptos."
        )


# =========================
# EXCEL - INSCRIPTOS
# =========================
def validar_y_leer_excel():
    global registros_cargados

    if not archivo_excel:
        messagebox.showwarning("Atención", "Primero tenés que seleccionar un archivo Excel.")
        return

    try:
        limpiar_log()
        escribir_log("Abriendo archivo Excel...")

        encabezados, faltantes, registros = leer_registros_desde_excel(archivo_excel)

        escribir_log(f"Hoja encontrada: {HOJA_OFICIAL}")
        escribir_log("Leyendo encabezados de la fila 1...")

        if faltantes:
            escribir_log("Advertencia: faltan algunas columnas esperadas del modelo:")
            for col in faltantes:
                escribir_log(f" - {col}")
        else:
            escribir_log("Se detectaron todas las columnas esperadas del modelo.")

        registros_cargados = registros

        escribir_log("")
        escribir_log(f"Se encontraron {len(registros)} registros válidos.")
        escribir_log("")

        if registros:
            escribir_log("Vista previa de los primeros registros:")
            escribir_log("-" * 70)

            for item in registros[:15]:
                escribir_log(
                    f"Fila {item['fila_excel']} | DNI: {item['dni']} | "
                    f"Nombre: {item['nombre']} | Correo: {item['correo']}"
                )

            if len(registros) > 15:
                escribir_log("")
                escribir_log(f"... y {len(registros) - 15} registros más.")

            messagebox.showinfo(
                "Lectura completada",
                f"El archivo es válido.\n\nSe encontraron {len(registros)} registros con DNI."
            )
        else:
            messagebox.showwarning(
                "Sin datos",
                "El archivo tiene la estructura correcta, pero no se encontraron registros con DNI."
            )
            escribir_log("No se encontraron filas con DNI para procesar.")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema al leer el archivo:\n\n{e}")
        escribir_log(f"ERROR GENERAL: {e}")


# =========================
# EXCEL - ASISTENCIA
# =========================
def validar_excel_asistencia():
    if not archivo_excel:
        messagebox.showwarning(
            "Atención",
            "Primero tenés que seleccionar un archivo Excel desde la pestaña Inscriptos."
        )
        return

    id_encuentro = obtener_id_encuentro()
    if not id_encuentro:
        return

    try:
        escribir_log("")
        escribir_log("Validando modelo de asistencia...")

        nombre_columna_encuentro, registros = leer_asistencia_desde_excel(archivo_excel, id_encuentro)

        con_valor = [r for r in registros if r["asistencia"] in ("p", "a")]
        presentes = [r for r in con_valor if r["asistencia"] == "p"]
        ausentes = [r for r in con_valor if r["asistencia"] == "a"]
        vacios = [r for r in registros if r["asistencia"] == ""]

        escribir_log(f"Columna detectada: {nombre_columna_encuentro}")
        escribir_log(f"Filas con asistencia definida: {len(con_valor)}")
        escribir_log(f"Presentes (p): {len(presentes)}")
        escribir_log(f"Ausentes (a): {len(ausentes)}")
        escribir_log(f"Sin definir: {len(vacios)}")

        if con_valor:
            escribir_log("")
            escribir_log("Vista previa de asistencia:")
            escribir_log("-" * 70)
            for item in con_valor[:15]:
                escribir_log(
                    f"Fila {item['fila_excel']} | DNI: {item['dni']} | "
                    f"Nombre: {item['nombre']} | Asistencia: {item['asistencia']}"
                )

        messagebox.showinfo(
            "Validación de asistencia",
            f"Se encontró la columna {nombre_columna_encuentro}.\n\n"
            f"Con valor: {len(con_valor)}\n"
            f"Presentes: {len(presentes)}\n"
            f"Ausentes: {len(ausentes)}\n"
            f"Vacíos: {len(vacios)}"
        )

    except Exception as e:
        messagebox.showerror("Error", f"No se pudo validar la asistencia:\n\n{e}")
        escribir_log(f"ERROR VALIDANDO ASISTENCIA: {e}")


# =========================
# INSCRIPTOS
# =========================
def iniciar_carga_inscriptos():
    global proceso_en_marcha
    global playwright_instance, contexto_persistente, pagina_actual

    if proceso_en_marcha:
        messagebox.showwarning("Proceso en curso", "Ya hay un proceso ejecutándose.")
        return

    if not archivo_excel:
        messagebox.showwarning("Atención", "Primero seleccioná un archivo Excel.")
        return

    if not registros_cargados:
        messagebox.showwarning(
            "Atención",
            "Primero validá el archivo y cargá los registros antes de iniciar la automatización."
        )
        return

    url_sistema = obtener_url_inscriptos()
    if not url_sistema:
        return

    registros_a_procesar = obtener_registros_a_procesar()
    if registros_a_procesar is None:
        return

    if not registros_a_procesar:
        messagebox.showwarning("Atención", "No hay registros para procesar.")
        return

    confirmar = messagebox.askyesno(
        "Confirmar carga",
        f"Se procesarán {len(registros_a_procesar)} registros.\n\n"
        f"Código de capacitación: {codigo_var.get().strip()}\n"
        f"URL final:\n{url_sistema}\n\n"
        f"¿Deseás continuar?"
    )

    if not confirmar:
        return

    proceso_en_marcha = True

    btn_excel.config(state="disabled")
    btn_validar.config(state="disabled")
    btn_cargar.config(state="disabled")

    try:
        playwright_instance, contexto_persistente, pagina_actual, _ = ejecutar_carga_inscriptos(
            ventana=ventana,
            escribir_log=escribir_log,
            codigo_capacitacion=codigo_var.get().strip(),
            url_sistema=url_sistema,
            registros_a_procesar=registros_a_procesar,
            modo_prueba=modo_prueba_var.get(),
            playwright_instance=playwright_instance,
            contexto_persistente=contexto_persistente,
            pagina_actual=pagina_actual,
        )
    finally:
        proceso_en_marcha = False
        btn_excel.config(state="normal")
        btn_validar.config(state="normal")
        btn_cargar.config(state="normal")


# =========================
# ASISTENCIA
# =========================
def iniciar_carga_asistencia():
    global proceso_en_marcha
    global playwright_instance, contexto_persistente, pagina_actual

    if proceso_en_marcha:
        messagebox.showwarning("Proceso en curso", "Ya hay un proceso ejecutándose.")
        return

    if not archivo_excel:
        messagebox.showwarning(
            "Atención",
            "Primero seleccioná un archivo Excel desde la pestaña Inscriptos."
        )
        return

    id_encuentro = obtener_id_encuentro()
    if not id_encuentro:
        return

    url_asistencia = obtener_url_asistencia()
    if not url_asistencia:
        return

    try:
        nombre_columna_encuentro, registros = leer_asistencia_desde_excel(archivo_excel, id_encuentro)
        registros_activos = [r for r in registros if r["asistencia"] in ("p", "a")]

        if not registros_activos:
            messagebox.showwarning(
                "Atención",
                f"No hay filas con 'p' o 'a' en la columna {nombre_columna_encuentro}."
            )
            return

        presentes = sum(1 for r in registros_activos if r["asistencia"] == "p")
        ausentes = sum(1 for r in registros_activos if r["asistencia"] == "a")

        confirmar = messagebox.askyesno(
            "Confirmar carga de asistencia",
            f"Encuentro: {id_encuentro}\n"
            f"Columna: {nombre_columna_encuentro}\n\n"
            f"Presentes: {presentes}\n"
            f"Ausentes: {ausentes}\n\n"
            f"¿Deseás continuar?"
        )

        if not confirmar:
            return

        proceso_en_marcha = True
        btn_cargar_asistencia.config(state="disabled")
        btn_validar_asistencia.config(state="disabled")

        playwright_instance, contexto_persistente, pagina_actual, _ = ejecutar_carga_asistencia(
            ventana=ventana,
            escribir_log=escribir_log,
            archivo_excel=archivo_excel,
            id_encuentro=id_encuentro,
            url_asistencia=url_asistencia,
            playwright_instance=playwright_instance,
            contexto_persistente=contexto_persistente,
            pagina_actual=pagina_actual,
        )

    except Exception as e:
        messagebox.showerror("Error", f"No se pudo preparar la carga de asistencia:\n\n{e}")
        escribir_log(f"ERROR PREPARANDO ASISTENCIA: {e}")

    finally:
        proceso_en_marcha = False
        btn_cargar_asistencia.config(state="normal")
        btn_validar_asistencia.config(state="normal")


# =========================
# FUNCIONES UI
# =========================
def funcion_extra_proximamente():
    messagebox.showinfo(
        "Próximamente",
        "Este espacio queda reservado para nuevas funciones."
    )


def al_cerrar_ventana():
    global proceso_en_marcha
    global playwright_instance, contexto_persistente, pagina_actual

    if proceso_en_marcha:
        cerrar = messagebox.askyesno(
            "Proceso en curso",
            "Hay un proceso en ejecución.\n\n¿Querés cerrar la aplicación de todos modos?"
        )
        if not cerrar:
            return

    if contexto_persistente is not None:
        cerrar_chrome = messagebox.askyesno(
            "Cerrar sesión de Chrome",
            "La sesión persistente de Chrome sigue abierta.\n\n"
            "¿Querés cerrarla al salir de la aplicación?"
        )
        if cerrar_chrome:
            playwright_instance, contexto_persistente, pagina_actual = cerrar_sesion_persistente(
                playwright_instance,
                contexto_persistente,
                pagina_actual,
                escribir_log
            )

    ventana.destroy()


def construir_interfaz():
    global ventana, cuadro_texto, spin_limite
    global label_archivo, label_archivo_asistencia
    global btn_excel, btn_validar, btn_cargar
    global btn_validar_asistencia, btn_cargar_asistencia
    global codigo_var, url_final_var, encuentro_var, modo_prueba_var

    ventana = tk.Tk()
    ventana.title("Carga de inscriptos y asistencia - Modelo oficial")
    ventana.geometry(WINDOW_WIDTH)
    ventana.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
    ventana.configure(bg=COLOR_FONDO)
    ventana.protocol("WM_DELETE_WINDOW", al_cerrar_ventana)

    aplicar_estilos()

    codigo_var = tk.StringVar()
    codigo_var.trace_add("write", actualizar_url_final)
    url_final_var = tk.StringVar()
    encuentro_var = tk.StringVar()
    modo_prueba_var = tk.BooleanVar(value=True)

    crear_header(ventana, HOJA_OFICIAL)
    tabs = crear_tabs_principales(ventana)

    callbacks = {
        "abrir_sistema_para_login": abrir_sistema_para_login,
        "cerrar_sesion_chrome_desde_boton": cerrar_sesion_chrome_desde_boton,
        "seleccionar_excel": seleccionar_excel,
        "validar_y_leer_excel": validar_y_leer_excel,
        "iniciar_carga_inscriptos": iniciar_carga_inscriptos,
        "validar_excel_asistencia": validar_excel_asistencia,
        "iniciar_carga_asistencia": iniciar_carga_asistencia,
        "funcion_extra_proximamente": funcion_extra_proximamente,
    }

    variables = {
        "codigo_var": codigo_var,
        "url_final_var": url_final_var,
        "encuentro_var": encuentro_var,
        "modo_prueba_var": modo_prueba_var,
    }

    widgets_inscriptos = crear_tab_inscriptos(tabs["tab_inscriptos"], callbacks, variables)
    widgets_asistencia = crear_tab_asistencia(tabs["tab_asistencia"], callbacks, variables)
    crear_tab_otras(tabs["tab_otras"], callbacks)
    crear_footer(ventana)

    cuadro_texto = widgets_inscriptos["cuadro_texto"]
    spin_limite = widgets_inscriptos["spin_limite"]
    label_archivo = widgets_inscriptos["label_archivo"]
    label_archivo_asistencia = widgets_asistencia["label_archivo_asistencia"]
    btn_excel = widgets_inscriptos["btn_excel"]
    btn_validar = widgets_inscriptos["btn_validar"]
    btn_cargar = widgets_inscriptos["btn_cargar"]
    btn_validar_asistencia = widgets_asistencia["btn_validar_asistencia"]
    btn_cargar_asistencia = widgets_asistencia["btn_cargar_asistencia"]

    return ventana


def main():
    app = construir_interfaz()
    app.mainloop()


if __name__ == "__main__":
    main()
