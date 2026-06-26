import flet as ft


def ia_view(page, state, render_view):
    return ft.Column(
        [
            ft.Text(
                "Asistente IA",
                size=30,
                weight=ft.FontWeight.BOLD
            ),

            ft.TextField(
                label="Información clínica",
                multiline=True,
                min_lines=8
            ),

            ft.ElevatedButton(
                "Generar evolución"
            ),

            ft.TextField(
                label="Resultado",
                multiline=True,
                min_lines=10
            )
        ]
    )