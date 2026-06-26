# =========================
# CLINIQ PRO - THEME SYSTEM
# =========================

# -------------------------
# COLOR PALETTE (SOFT DARK)
# -------------------------

# Base backgrounds (no negro puro)
PAGE_BG = "#0F172A"        # azul noche suave
SURFACE = "#111C2E"        # panel principal
CARD = "#162235"           # cards
SURFACE_ALT = "#1B2A3D"    # hover / secciones

# Borders suaves (no grises duros)
BORDER = "#2A3B52"
BORDER_SOFT = "#223044"

# Textos (evitar blanco puro)
TEXT = "#E6EDF7"
TEXT_SECONDARY = "#A9B7C6"
TEXT_MUTED = "#7F92A6"

# Acentos (colores funcionales suaves)
PRIMARY = "#4C8DFF"        # azul médico moderno
PRIMARY_SOFT = "#2E5FB8"

SUCCESS = "#3CCB7F"
WARNING = "#F2B84B"
ERROR = "#EF6B6B"
INFO = "#4FD1C5"


# -------------------------
# SPACING SYSTEM
# -------------------------

SPACING_XXS = 4
SPACING_XS = 8
SPACING_SM = 12
SPACING_MD = 16
SPACING_LG = 24
SPACING_XL = 32
SPACING_XXL = 48


# -------------------------
# BORDER RADIUS SYSTEM
# -------------------------

RADIUS_SM = 8
RADIUS_MD = 12
RADIUS_LG = 16
RADIUS_XL = 20
RADIUS_PILL = 999


# -------------------------
# TYPOGRAPHY SYSTEM
# -------------------------

FONT_SIZE_XS = 11
FONT_SIZE_SM = 13
FONT_SIZE_MD = 15
FONT_SIZE_LG = 18
FONT_SIZE_XL = 24
FONT_SIZE_XXL = 32

FONT_WEIGHT_NORMAL = 400
FONT_WEIGHT_MEDIUM = 500
FONT_WEIGHT_SEMIBOLD = 600
FONT_WEIGHT_BOLD = 700


# -------------------------
# ELEVATION / SHADOW (FUTURO)
# -------------------------

ELEVATION_SM = 1
ELEVATION_MD = 3
ELEVATION_LG = 6


# -------------------------
# SEMANTIC HELPERS
# -------------------------

def bg():
    return PAGE_BG

def surface():
    return SURFACE

def card_bg():
    return CARD

def border():
    return BORDER

def text():
    return TEXT

def text_secondary():
    return TEXT_SECONDARY


# -------------------------
# COMPONENT COLORS (OPTIONAL USE)
# -------------------------

def primary():
    return PRIMARY

def success():
    return SUCCESS

def warning():
    return WARNING

def error():
    return ERROR

def info():
    return INFO