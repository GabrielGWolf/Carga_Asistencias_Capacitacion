import tkinter as tk
from tkinter import ttk

from theme import (
    COLOR_AZUL,
    COLOR_BLANCO,
    COLOR_BORDE,
    COLOR_CARD,
    COLOR_FONDO,
    COLOR_TEXTO,
    COLOR_TEXTO_SECUNDARIO,
)


def crear_header(ventana, hoja_oficial):
    header = tk.Frame(ventana, bg=COLOR_AZUL, height=110)
    header.pack(fill="x")
    header.pack_propagate(False)

    header_inner = tk.Frame(header, bg=COLOR_AZUL)
    header_inner.pack(fill="both", expand=True, padx=24, pady=18)

    titulo = tk.Label(
        header_inner,
        text="Carga de inscriptos y asistencia",
        font=("Segoe UI", 20, "bold"),
        bg=COLOR_AZUL,
        fg=COLOR_BLANCO
    )
    titulo.pack(anchor="w")

    subtitulo = tk.Label(
        header_inner,
        text=f"Modelo oficial: hoja '{hoja_oficial}' con columna obligatoria 'DNI'",
        font=("Segoe UI", 10),
        bg=COLOR_AZUL,
        fg=COLOR_BLANCO
    )
    subtitulo.pack(anchor="w", pady=(6, 0))

    return {
        "header": header,
        "header_inner": header_inner,
        "titulo": titulo,
        "subtitulo": subtitulo,
    }


def crear_footer(ventana):
    footer = tk.Frame(
        ventana,
        bg=COLOR_BLANCO,
        height=60,
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightthickness=1
    )
    footer.pack(fill="x", side="bottom")
    footer.pack_propagate(False)

    footer_inner = tk.Frame(footer, bg=COLOR_BLANCO)
    footer_inner.pack(fill="both", expand=True, padx=18, pady=8)

    label_footer_1 = tk.Label(
        footer_inner,
        text="Ministerio de Educación",
        font=("Segoe UI", 10, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_AZUL
    )
    label_footer_1.pack(anchor="w")

    label_footer_2 = tk.Label(
        footer_inner,
        text="Herramienta interna para carga de inscriptos y asistencia",
        font=("Segoe UI", 9),
        bg=COLOR_BLANCO,
        fg=COLOR_TEXTO_SECUNDARIO
    )
    label_footer_2.pack(anchor="w")

    return {
        "footer": footer,
        "footer_inner": footer_inner,
        "label_footer_1": label_footer_1,
        "label_footer_2": label_footer_2,
    }


def crear_tabs_principales(ventana):
    contenedor = tk.Frame(ventana, bg=COLOR_FONDO)
    contenedor.pack(fill="both", expand=True, padx=18, pady=18)

    notebook = ttk.Notebook(contenedor, style="App.TNotebook")
    notebook.pack(fill="both", expand=True)

    tab_inscriptos = tk.Frame(notebook, bg=COLOR_FONDO)
    tab_asistencia = tk.Frame(notebook, bg=COLOR_FONDO)
    tab_otras = tk.Frame(notebook, bg=COLOR_FONDO)

    notebook.add(tab_inscriptos, text="Inscriptos")
    notebook.add(tab_asistencia, text="Asistencia")
    notebook.add(tab_otras, text="Otras funciones")

    return {
        "contenedor": contenedor,
        "notebook": notebook,
        "tab_inscriptos": tab_inscriptos,
        "tab_asistencia": tab_asistencia,
        "tab_otras": tab_otras,
    }


def crear_tab_inscriptos(parent, callbacks, variables):
    card_inscriptos = tk.Frame(
        parent,
        bg=COLOR_CARD,
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightcolor=COLOR_BORDE,
        highlightthickness=1
    )
    card_inscriptos.pack(fill="both", expand=True, padx=6, pady=6)

    frame_superior = tk.Frame(card_inscriptos, bg=COLOR_CARD)
    frame_superior.pack(fill="x", padx=18, pady=18)

    label_seccion_ins = tk.Label(
        frame_superior,
        text="Gestión de inscriptos",
        font=("Segoe UI", 14, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_AZUL
    )
    label_seccion_ins.pack(anchor="w", pady=(0, 12))

    frame_codigo = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_codigo.pack(fill="x", pady=6)

    label_codigo = tk.Label(
        frame_codigo,
        text="Código de capacitación",
        font=("Segoe UI", 10, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_TEXTO
    )
    label_codigo.pack(anchor="w")

    entry_codigo = tk.Entry(
        frame_codigo,
        textvariable=variables["codigo_var"],
        width=40,
        relief="solid",
        bd=1,
        font=("Segoe UI", 10)
    )
    entry_codigo.pack(fill="x", pady=6, ipady=6)

    frame_url = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_url.pack(fill="x", pady=6)

    label_url = tk.Label(
        frame_url,
        text="URL final generada",
        font=("Segoe UI", 10, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_TEXTO
    )
    label_url.pack(anchor="w")

    entry_url_final = tk.Entry(
        frame_url,
        textvariable=variables["url_final_var"],
        width=120,
        state="readonly",
        readonlybackground="#F3F8FB",
        fg=COLOR_TEXTO_SECUNDARIO,
        relief="solid",
        bd=1,
        font=("Segoe UI", 10)
    )
    entry_url_final.pack(fill="x", pady=6, ipady=6)

    frame_prueba = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_prueba.pack(fill="x", pady=10)

    check_prueba = tk.Checkbutton(
        frame_prueba,
        text="Modo prueba",
        variable=variables["modo_prueba_var"],
        bg=COLOR_CARD,
        fg=COLOR_TEXTO,
        activebackground=COLOR_CARD,
        activeforeground=COLOR_TEXTO,
        selectcolor=COLOR_BLANCO,
        font=("Segoe UI", 10)
    )
    check_prueba.pack(side="left", padx=(0, 12))

    label_limite = tk.Label(
        frame_prueba,
        text="Cantidad máxima a procesar",
        font=("Segoe UI", 10),
        bg=COLOR_CARD,
        fg=COLOR_TEXTO
    )
    label_limite.pack(side="left", padx=5)

    spin_limite = tk.Spinbox(
        frame_prueba,
        from_=1,
        to=9999,
        width=8,
        font=("Segoe UI", 10),
        relief="solid",
        bd=1
    )
    spin_limite.pack(side="left", padx=8, ipady=4)
    spin_limite.delete(0, tk.END)
    spin_limite.insert(0, "5")

    frame_botonera_superior = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_botonera_superior.pack(fill="x", pady=14)

    btn_abrir_sistema = ttk.Button(
        frame_botonera_superior,
        text="Abrir sistema / iniciar sesión",
        command=callbacks["abrir_sistema_para_login"],
        style="Primary.TButton"
    )
    btn_abrir_sistema.pack(side="left", padx=(0, 10))

    btn_cerrar_sesion = ttk.Button(
        frame_botonera_superior,
        text="Cerrar sesión Chrome",
        command=callbacks["cerrar_sesion_chrome_desde_boton"],
        style="Secondary.TButton"
    )
    btn_cerrar_sesion.pack(side="left")

    frame_acciones_excel = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_acciones_excel.pack(fill="x", pady=(8, 6))

    btn_excel = ttk.Button(
        frame_acciones_excel,
        text="Seleccionar archivo Excel",
        command=callbacks["seleccionar_excel"],
        style="Secondary.TButton"
    )
    btn_excel.pack(side="left", padx=(0, 10))

    btn_validar = ttk.Button(
        frame_acciones_excel,
        text="Validar modelo y leer registros",
        command=callbacks["validar_y_leer_excel"],
        style="Secondary.TButton"
    )
    btn_validar.pack(side="left")

    label_archivo = tk.Label(
        frame_superior,
        text="No se seleccionó ningún archivo",
        wraplength=980,
        justify="left",
        bg=COLOR_CARD,
        fg=COLOR_TEXTO_SECUNDARIO,
        font=("Segoe UI", 10)
    )
    label_archivo.pack(anchor="w", pady=(6, 12))

    frame_botones_carga = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_botones_carga.pack(fill="x", pady=(0, 6))

    btn_cargar = ttk.Button(
        frame_botones_carga,
        text="Iniciar carga de inscriptos",
        command=callbacks["iniciar_carga_inscriptos"],
        style="Accent.TButton"
    )
    btn_cargar.pack(side="left")

    frame_texto = tk.Frame(card_inscriptos, bg=COLOR_CARD)
    frame_texto.pack(fill="both", expand=True, padx=18, pady=(0, 18))

    label_log = tk.Label(
        frame_texto,
        text="Registro de actividad",
        font=("Segoe UI", 11, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_AZUL
    )
    label_log.pack(anchor="w", pady=(0, 8))

    contenedor_log = tk.Frame(
        frame_texto,
        bg=COLOR_BLANCO,
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightthickness=1
    )
    contenedor_log.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(contenedor_log)
    scrollbar.pack(side="right", fill="y")

    cuadro_texto = tk.Text(
        contenedor_log,
        wrap="word",
        yscrollcommand=scrollbar.set,
        bg=COLOR_BLANCO,
        fg=COLOR_TEXTO,
        relief="flat",
        font=("Consolas", 10),
        padx=12,
        pady=12
    )
    cuadro_texto.pack(side="left", fill="both", expand=True)

    scrollbar.config(command=cuadro_texto.yview)

    return {
        "card_inscriptos": card_inscriptos,
        "entry_codigo": entry_codigo,
        "entry_url_final": entry_url_final,
        "check_prueba": check_prueba,
        "spin_limite": spin_limite,
        "btn_abrir_sistema": btn_abrir_sistema,
        "btn_cerrar_sesion": btn_cerrar_sesion,
        "btn_excel": btn_excel,
        "btn_validar": btn_validar,
        "btn_cargar": btn_cargar,
        "label_archivo": label_archivo,
        "cuadro_texto": cuadro_texto,
        "scrollbar": scrollbar,
    }


def crear_tab_asistencia(parent, callbacks, variables):
    card_asistencia = tk.Frame(
        parent,
        bg=COLOR_CARD,
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightcolor=COLOR_BORDE,
        highlightthickness=1
    )
    card_asistencia.pack(fill="both", expand=True, padx=6, pady=6)

    frame_asistencia = tk.Frame(card_asistencia, bg=COLOR_CARD)
    frame_asistencia.pack(fill="both", expand=True, padx=18, pady=18)

    label_seccion_asis = tk.Label(
        frame_asistencia,
        text="Gestión de asistencia",
        font=("Segoe UI", 14, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_AZUL
    )
    label_seccion_asis.pack(anchor="w", pady=(0, 12))

    label_encuentro = tk.Label(
        frame_asistencia,
        text="ID del encuentro",
        font=("Segoe UI", 10, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_TEXTO
    )
    label_encuentro.pack(anchor="w")

    entry_encuentro = tk.Entry(
        frame_asistencia,
        textvariable=variables["encuentro_var"],
        width=30,
        relief="solid",
        bd=1,
        font=("Segoe UI", 10)
    )
    entry_encuentro.pack(fill="x", pady=6, ipady=6)

    label_info_columna = tk.Label(
        frame_asistencia,
        text=(
            "Se utilizará el mismo archivo Excel seleccionado en la pestaña Inscriptos.\n"
            "La app buscará una columna con formato ENCUENTRO_<ID>. Ejemplo: ENCUENTRO_30."
        ),
        justify="left",
        bg=COLOR_CARD,
        fg=COLOR_TEXTO_SECUNDARIO,
        font=("Segoe UI", 10)
    )
    label_info_columna.pack(anchor="w", pady=(2, 10))

    label_archivo_asistencia = tk.Label(
        frame_asistencia,
        text="No hay archivo seleccionado. Usá el selector de la pestaña Inscriptos.",
        wraplength=980,
        justify="left",
        bg=COLOR_CARD,
        fg=COLOR_TEXTO_SECUNDARIO,
        font=("Segoe UI", 10)
    )
    label_archivo_asistencia.pack(anchor="w", pady=(0, 14))

    frame_botones_asistencia = tk.Frame(frame_asistencia, bg=COLOR_CARD)
    frame_botones_asistencia.pack(fill="x", pady=6)

    btn_validar_asistencia = ttk.Button(
        frame_botones_asistencia,
        text="Validar asistencia del encuentro",
        command=callbacks["validar_excel_asistencia"],
        style="Secondary.TButton"
    )
    btn_validar_asistencia.pack(side="left", padx=(0, 10))

    btn_cargar_asistencia = ttk.Button(
        frame_botones_asistencia,
        text="Iniciar carga de asistencia",
        command=callbacks["iniciar_carga_asistencia"],
        style="Accent.TButton"
    )
    btn_cargar_asistencia.pack(side="left")

    label_tip_asistencia = tk.Label(
        frame_asistencia,
        text=(
            "La carga de asistencia usará la misma sesión de Chrome.\n"
            "Valores válidos en la columna del encuentro: p, a o vacío."
        ),
        justify="left",
        bg=COLOR_CARD,
        fg=COLOR_TEXTO_SECUNDARIO,
        font=("Segoe UI", 10)
    )
    label_tip_asistencia.pack(anchor="w", pady=(14, 0))

    return {
        "card_asistencia": card_asistencia,
        "entry_encuentro": entry_encuentro,
        "label_archivo_asistencia": label_archivo_asistencia,
        "btn_validar_asistencia": btn_validar_asistencia,
        "btn_cargar_asistencia": btn_cargar_asistencia,
    }


def crear_tab_otras(parent, callbacks):
    card_otras = tk.Frame(
        parent,
        bg=COLOR_CARD,
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightcolor=COLOR_BORDE,
        highlightthickness=1
    )
    card_otras.pack(fill="both", expand=True, padx=6, pady=6)

    contenedor_otras = tk.Frame(card_otras, bg=COLOR_CARD)
    contenedor_otras.pack(fill="both", expand=True, padx=24, pady=24)

    lbl_otras = tk.Label(
        contenedor_otras,
        text="Espacio reservado para nuevas herramientas",
        font=("Segoe UI", 15, "bold"),
        bg=COLOR_CARD,
        fg=COLOR_AZUL
    )
    lbl_otras.pack(pady=(20, 8))

    desc_otras = tk.Label(
        contenedor_otras,
        text="Acá podemos sumar más procesos, reportes o automatizaciones más adelante.",
        font=("Segoe UI", 10),
        bg=COLOR_CARD,
        fg=COLOR_TEXTO_SECUNDARIO
    )
    desc_otras.pack(pady=(0, 16))

    btn_otras = ttk.Button(
        contenedor_otras,
        text="Reservado para futuras funciones",
        command=callbacks["funcion_extra_proximamente"],
        style="Primary.TButton"
    )
    btn_otras.pack()

    return {
        "card_otras": card_otras,
        "lbl_otras": lbl_otras,
        "desc_otras": desc_otras,
        "btn_otras": btn_otras,
    }
