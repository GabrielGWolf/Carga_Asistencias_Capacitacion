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
    # Quitamos height=110 y pack_propagate(False)
    header = tk.Frame(ventana, bg=COLOR_AZUL)
    header.pack(fill="x")

    header_inner = tk.Frame(header, bg=COLOR_AZUL)
    # Ajustamos el pady para dar el espacio visual elásticamente
    header_inner.pack(fill="both", expand=True, padx=24, pady=12)

    titulo = tk.Label(
        header_inner,
        text="Carga de inscriptos y asistencia",
        font=("Segoe UI", 18, "bold"), # Bajamos un pelín a 18 para pantallas chicas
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
    subtitulo.pack(anchor="w", pady=(4, 0))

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
        bd=1,
        relief="solid",
        highlightbackground=COLOR_BORDE,
        highlightthickness=1
    )
    footer.pack(fill="x", side="bottom")

    footer_inner = tk.Frame(footer, bg=COLOR_BLANCO)
    footer_inner.pack(fill="both", expand=True, padx=18, pady=6)

    # --- TEXTO CORREGIDO PARA LA DGRHS ---
    label_footer_1 = tk.Label(
        footer_inner,
        text="DGRHS - Sistema Provincial de Salud - MSP",
        font=("Segoe UI", 9, "bold"),
        bg=COLOR_BLANCO,
        fg=COLOR_AZUL
    )
    label_footer_1.pack(anchor="w")

    label_footer_2 = tk.Label(
        footer_inner,
        text="Herramienta interna para automatización de carga en SIARHU",
        font=("Segoe UI", 8),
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
        highlightthickness=1
    )
    card_inscriptos.pack(fill="both", expand=True, padx=6, pady=6)

    # --- CONFIGURAMOS GRID PARA COMPORTAMIENTO ELÁSTICO ---
    card_inscriptos.rowconfigure(0, weight=0) # Controles fijos arriba
    card_inscriptos.rowconfigure(1, weight=1) # El Log se estira/achica según el monitor
    card_inscriptos.columnconfigure(0, weight=1)

    # Frame Superior de controles (Empaquetamos con grid en la fila 0)
    frame_superior = tk.Frame(card_inscriptos, bg=COLOR_CARD)
    frame_superior.grid(row=0, column=0, sticky="ew", padx=18, pady=10)

    label_seccion_ins = tk.Label(
        frame_superior,
        text="Gestión de inscriptos",
        font=("Segoe UI", 12, "bold"), # Un toque más compacto
        bg=COLOR_CARD,
        fg=COLOR_AZUL
    )
    label_seccion_ins.pack(anchor="w", pady=(0, 4))

    # --- ENTRADAS DE DATOS COMPACTAS ---
    # Colocamos Código y URL final en la misma fila o más juntos
    frame_inputs = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_inputs.pack(fill="x", pady=2)
    
    label_codigo = tk.Label(frame_inputs, text="Código de capacitación:", font=("Segoe UI", 9, "bold"), bg=COLOR_CARD, fg=COLOR_TEXTO)
    label_codigo.pack(side="left", padx=(0, 5))
    
    entry_codigo = tk.Entry(frame_inputs, textvariable=variables["codigo_var"], width=15, relief="solid", bd=1, font=("Segoe UI", 10))
    entry_codigo.pack(side="left", padx=(0, 15))

    label_url = tk.Label(frame_inputs, text="URL:", font=("Segoe UI", 9, "bold"), bg=COLOR_CARD, fg=COLOR_TEXTO)
    label_url.pack(side="left", padx=(0, 5))
    
    entry_url_final = tk.Entry(frame_inputs, textvariable=variables["url_final_var"], state="readonly", readonlybackground="#F3F8FB", fg=COLOR_TEXTO_SECUNDARIO, relief="solid", bd=1, font=("Segoe UI", 10))
    entry_url_final.pack(side="left", fill="x", expand=True)

    # --- PRUEBA Y LÍMITE ---
    frame_prueba = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_prueba.pack(fill="x", pady=4)

    check_prueba = tk.Checkbutton(frame_prueba, text="Modo prueba", variable=variables["modo_prueba_var"], bg=COLOR_CARD, fg=COLOR_TEXTO, font=("Segoe UI", 10), activebackground=COLOR_CARD)
    check_prueba.pack(side="left", padx=(0, 10))

    label_limite = tk.Label(frame_prueba, text="Cant. máx:", font=("Segoe UI", 10), bg=COLOR_CARD, fg=COLOR_TEXTO)
    label_limite.pack(side="left")

    spin_limite = tk.Spinbox(frame_prueba, from_=1, to=9999, width=5, font=("Segoe UI", 10), relief="solid", bd=1)
    spin_limite.pack(side="left", padx=5)
    spin_limite.delete(0, tk.END)
    spin_limite.insert(0, "5")

    # --- BOTONERAS COMBINADAS EN MENOS FILAS ---
    frame_botonera = tk.Frame(frame_superior, bg=COLOR_CARD)
    frame_botonera.pack(fill="x", pady=6)

    ttk.Button(frame_botonera, text="Abrir Chrome", command=callbacks["abrir_sistema_para_login"], style="Primary.TButton").pack(side="left", padx=(0, 6))
    ttk.Button(frame_botonera, text="Cerrar Chrome", command=callbacks["cerrar_sesion_chrome_desde_boton"], style="Secondary.TButton").pack(side="left", padx=(0, 15))
    ttk.Button(frame_botonera, text="Buscar Excel", command=callbacks["seleccionar_excel"], style="Secondary.TButton").pack(side="left", padx=(0, 6))
    ttk.Button(frame_botonera, text="Validar Excel", command=callbacks["validar_y_leer_excel"], style="Secondary.TButton").pack(side="left", padx=(0, 15))
    ttk.Button(frame_botonera, text="Iniciar Carga", command=callbacks["iniciar_carga_inscriptos"], style="Accent.TButton").pack(side="left")

    label_archivo = tk.Label(
        frame_superior, text="No se seleccionó ningún archivo",
        wraplength=800, justify="left", bg=COLOR_CARD, fg=COLOR_TEXTO_SECUNDARIO, font=("Segoe UI", 9)
    )
    label_archivo.pack(anchor="w", pady=(4, 0))

    # --- REGISTRO DE ACTIVIDAD (Fila 1: Se estira dinámicamente) ---
    frame_texto = tk.Frame(card_inscriptos, bg=COLOR_CARD)
    frame_texto.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 10))

    label_log = tk.Label(frame_texto, text="Registro de actividad", font=("Segoe UI", 10, "bold"), bg=COLOR_CARD, fg=COLOR_AZUL)
    label_log.pack(anchor="w", pady=(0, 4))

    contenedor_log = tk.Frame(frame_texto, bg=COLOR_BLANCO, bd=1, relief="solid", highlightbackground=COLOR_BORDE, highlightthickness=1)
    contenedor_log.pack(fill="both", expand=True)

    scrollbar = tk.Scrollbar(contenedor_log)
    scrollbar.pack(side="right", fill="y")

    cuadro_texto = tk.Text(contenedor_log, wrap="word", yscrollcommand=scrollbar.set, bg=COLOR_BLANCO, fg=COLOR_TEXTO, relief="flat", font=("Consolas", 9), padx=10, pady=10)
    cuadro_texto.pack(side="left", fill="both", expand=True)
    scrollbar.config(command=cuadro_texto.yview)

    return {
        "card_inscriptos": card_inscriptos,
        "entry_codigo": entry_codigo,
        "entry_url_final": entry_url_final,
        "check_prueba": check_prueba,
        "spin_limite": spin_limite,
        "btn_abrir_sistema": None, # Mantené mapeos si los usás en app.py, o mapealos a los nuevos
        "btn_cerrar_sesion": None,
        "btn_excel": None,
        "btn_validar": None,
        "btn_cargar": None,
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
