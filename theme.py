from tkinter import ttk

# =========================
# PALETA MINISTERIAL
# =========================
COLOR_NEGRO = "#000000"
COLOR_AZUL = "#005CA2"
COLOR_CELESTE = "#84CFED"
COLOR_AMBAR = "#FEC800"
COLOR_BLANCO = "#FFFFFF"

COLOR_FONDO = "#F7FAFC"
COLOR_CARD = "#FFFFFF"
COLOR_BORDE = "#D6EAF5"
COLOR_TEXTO = "#1F2937"
COLOR_TEXTO_SECUNDARIO = "#4B5563"
COLOR_BOTON_SECUNDARIO = "#E8F3FA"
COLOR_BOTON_SECUNDARIO_HOVER = "#D9EDF8"

WINDOW_WIDTH = "1180x880"
WINDOW_MIN_WIDTH = 1080
WINDOW_MIN_HEIGHT = 760


def aplicar_estilos():
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "App.TNotebook",
        background=COLOR_FONDO,
        borderwidth=0
    )

    style.configure(
        "App.TNotebook.Tab",
        background=COLOR_BLANCO,
        foreground=COLOR_TEXTO,
        padding=(18, 10),
        font=("Segoe UI", 10, "bold"),
        borderwidth=0
    )

    style.map(
        "App.TNotebook.Tab",
        background=[("selected", COLOR_AZUL), ("active", COLOR_CELESTE)],
        foreground=[("selected", COLOR_BLANCO), ("active", COLOR_NEGRO)]
    )

    style.configure(
        "Primary.TButton",
        font=("Segoe UI", 10, "bold"),
        padding=(18, 10),
        background=COLOR_AZUL,
        foreground=COLOR_BLANCO,
        borderwidth=0,
        focusthickness=0,
        relief="flat"
    )
    style.map(
        "Primary.TButton",
        background=[
            ("disabled", "#9CBBD3"),
            ("active", "#0A6EB8")
        ],
        foreground=[
            ("disabled", COLOR_BLANCO),
            ("active", COLOR_BLANCO)
        ]
    )

    style.configure(
        "Secondary.TButton",
        font=("Segoe UI", 10),
        padding=(16, 10),
        background=COLOR_BOTON_SECUNDARIO,
        foreground=COLOR_AZUL,
        borderwidth=0,
        focusthickness=0,
        relief="flat"
    )
    style.map(
        "Secondary.TButton",
        background=[
            ("disabled", "#EEF3F7"),
            ("active", COLOR_BOTON_SECUNDARIO_HOVER)
        ],
        foreground=[
            ("disabled", "#7A8B96"),
            ("active", COLOR_AZUL)
        ]
    )

    style.configure(
        "Accent.TButton",
        font=("Segoe UI", 10, "bold"),
        padding=(18, 10),
        background=COLOR_AMBAR,
        foreground=COLOR_NEGRO,
        borderwidth=0,
        focusthickness=0,
        relief="flat"
    )
    style.map(
        "Accent.TButton",
        background=[
            ("disabled", "#F3E39A"),
            ("active", "#FFD633")
        ],
        foreground=[
            ("disabled", COLOR_NEGRO),
            ("active", COLOR_NEGRO)
        ]
    )
