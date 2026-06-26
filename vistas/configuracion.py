import flet as ft

from vistas import theme
from vistas.ui_common import card, section_header


def configuracion_view(page: ft.Page, state, refresh):
    return ft.Container(
        expand=True,
        padding=theme.SPACING_LG,
        content=ft.Column(
            [
                section_header(
                    "Configuración",
                    "Ajustes visuales del sistema.",
                ),

                # =========================
                # APARIENCIA
                # =========================
                card(
                    ft.Column(
                        [
                            ft.Text(
                                "Apariencia",
                                size=theme.FONT_SIZE_LG,
                                weight=ft.FontWeight.BOLD,
                                color=theme.TEXT,
                            ),

                            ft.Switch(
                                label="Modo oscuro (fijo en sistema)",
                                value=True,
                                disabled=True,
                            ),
                        ],
                        spacing=theme.SPACING_SM,
                    ),
                    expand=True,
                ),
            ],
            spacing=theme.SPACING_LG,
            expand=True,
        ),
    )