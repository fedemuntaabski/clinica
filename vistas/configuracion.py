import flet as ft

from vistas.ui_common import card, pill, section_header


def configuracion_view(page: ft.Page, state, refresh):
    def toggle_dark_mode(e):
        state["dark_mode"] = e.control.value
        refresh()

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header("Configuración", "Base futura para preferencias, automatización y persistencia."),
                ft.Row(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.Text("Apariencia", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.Switch(label="Modo oscuro profesional", value=state.get("dark_mode", False), on_change=toggle_dark_mode),
                                    ft.Switch(label="Compactar navegación", value=False),
                                    ft.Switch(label="Resaltar turnos críticos", value=True),
                                ],
                                spacing=10,
                            ),
                            expand=True,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Base del consultorio", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.TextField(label="Nombre del sistema", value="Cliniq Pro"),
                                    ft.TextField(label="Profesional principal", value="Dra. Lucía Gómez"),
                                    ft.TextField(label="Horario operativo", value="08:00 - 20:00"),
                                    pill("sin persistencia aún", bg="#FFF3DB"),
                                ],
                                spacing=10,
                            ),
                            expand=True,
                        ),
                    ],
                    spacing=12,
                    expand=True,
                ),
                card(
                    ft.Column(
                        [
                            ft.Text("Próxima capa técnica", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                            ft.Text("Esta primera fase queda lista para sumar base de datos, login y sincronización sin reescribir la navegación.", size=12, color="#334155"),
                        ],
                        spacing=8,
                    ),
                    expand=True,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )