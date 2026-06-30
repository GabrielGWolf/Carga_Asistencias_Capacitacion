# =========================
# CONFIGURACION DEL MODELO
# =========================

HOJA_OFICIAL = "DGRHS.CAP.R07"

COLUMNAS_ESPERADAS = [
    "DNI",
    "APELLIDO Y NOMBRE",
    "CORREO ELECTRONICO",
    "OBSERVACIONES",
]

# =========================
# CONFIGURACION DE URL
# =========================

BASE_URL_INSCRIPTOS = (
    "http://192.168.10.41/capacitacion/index.php?r=capacitando/inscripcion&id="
)

BASE_URL_ASISTENCIA = (
    "http://192.168.10.41/capacitacion/index.php?r=encuentro/asistencia&id="
)

# =========================
# CONFIGURACION PLAYWRIGHT - INSCRIPTOS
# =========================

SELECTOR_CAMPO_DNI = "#personaAuto"
SELECTOR_OPCION_AUTOCOMPLETE = ".ui-menu-item a"
SELECTOR_BOTON_AGREGAR = "button:has-text('Agregar')"

ESPERA_AUTOCOMPLETE_MS = 2000
DEMORA_ESCRITURA_MS = 50
DEMORA_POST_AGREGAR_MS = 500

# =========================
# CONFIGURACION PLAYWRIGHT - ASISTENCIA
# =========================

# Selector global genérico; la lógica fina la hace seleccionar_modo_global_asistencia
SELECTOR_ASISTENCIA_GLOBAL = "select"

SELECTOR_BOTON_GRABAR = (
    "button:has-text('Grabar'), input[type='submit'][value='Grabar']"
)

ESPERA_CARGA_TABLA_MS = 5000
DEMORA_POST_CHECK_MS = 150