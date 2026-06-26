import flet as ft

from vistas.mock_data import build_ai_evolution, format_date, selected_patient
from vistas.ui_common import card, pill, section_header, timeline_item


def historia_clinica_view(page: ft.Page, state, refresh):
    patient = selected_patient(state)
    if not patient:
        return ft.Container(content=ft.Text("Sin paciente seleccionado"), padding=24)

    def generate_ai(e):
        state["ai_result"] = build_ai_evolution(patient)
        refresh()

    evolutions = list(reversed(patient["evoluciones"]))

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header(
                    "Historia clínica",
                    f"Ficha profunda del paciente seleccionado: {patient['nombre']}.",
                    trailing=ft.Row([pill(f"DNI {patient['dni']}"), pill(patient["diagnostico_base"], bg="#E8F5EE")], spacing=8),
                ),
                ft.Row(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.Text(patient["nombre"], size=22, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.Text(f"Edad: {patient['edad']} años", size=12, color="#334155"),
                                    ft.Text(f"Teléfono: {patient['telefono']}", size=12, color="#334155"),
                                    ft.Text(f"Dirección: {patient['direccion']}", size=12, color="#334155"),
                                    ft.Divider(height=1, color="#E3EAF2"),
                                    ft.Text("Diagnósticos", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Column([ft.Text(f"• {item}", size=12, color="#334155") for item in patient["diagnosticos"]], spacing=6),
                                    ft.Text("Tratamientos", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Column([ft.Text(f"• {item}", size=12, color="#334155") for item in patient["tratamientos"]], spacing=6),
                                ],
                                spacing=8,
                            ),
                            width=360,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Row([ft.Text("Evoluciones clínicas", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), pill("cronológico", bg="#E8EEF8")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Column([timeline_item(format_date(item["fecha"]), item["profesional"], item["estado"], item["texto"], status="nota") for item in evolutions], spacing=10, scroll=ft.ScrollMode.AUTO, expand=True),
                                ],
                                spacing=12,
                                expand=True,
                            ),
                            expand=True,
                        ),
                    ],
                    spacing=12,
                    expand=True,
                ),
                ft.Row(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.Text("Resumen clínico automático", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.Text("El botón simula la futura integración IA sin depender de backend.", size=12, color="#64748B"),
                                    ft.ElevatedButton("Generar evolución con IA", on_click=generate_ai),
                                    ft.TextField(value=state.get("ai_result", ""), multiline=True, min_lines=7, max_lines=10, read_only=True),
                                ],
                                spacing=10,
                            ),
                            expand=True,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Datos resumidos", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.Text(f"Estado: {patient['estado']}", size=12, color="#334155"),
                                    ft.Text(f"Última evolución: {format_date(evolutions[0]['fecha']) if evolutions else '-'}", size=12, color="#334155"),
                                    ft.Text(f"Total de evoluciones: {len(evolutions)}", size=12, color="#334155"),
                                ],
                                spacing=8,
                            ),
                            width=320,
                        ),
                    ],
                    spacing=12,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )