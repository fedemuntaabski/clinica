import flet as ft

from vistas.mock_data import appointments_for_patient, filtered_patients, format_date, patient_by_id, selected_patient
from vistas.ui_common import card, pill, section_header, timeline_item


def pacientes_view(page: ft.Page, state, refresh):
    patients = filtered_patients(state)
    current = selected_patient(state) or (patients[0] if patients else state["patients"][0])

    def select_patient(patient_id):
        state["selected_patient_id"] = patient_id
        state["selected_appointment_id"] = None
        state["ai_result"] = ""
        refresh()

    def on_search(e):
        state["patient_search"] = e.control.value
        refresh()

    patient_tiles = []
    for patient in patients:
        selected = patient["id"] == current["id"]
        patient_tiles.append(
            card(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Text(patient["nombre"], size=14, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                pill(patient["estado"], bg="#E8F5EE" if patient["estado"] == "Activo" else "#FFF3DB"),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        ft.Text(f"DNI {patient['dni']}", size=12, color="#475569"),
                        ft.Text(f"{patient['edad']} años - {patient['diagnostico_base']}", size=12, color="#64748B"),
                    ],
                    spacing=4,
                ),
                padding=14,
                bgcolor="#F8FAFC" if selected else "#FFFFFF",
                border_color="#93C5FD" if selected else "#E3EAF2",
                on_click=lambda e, patient_id=patient["id"]: select_patient(patient_id),
            )
        )

    patient_appointments = appointments_for_patient(state, current["id"])
    evolutions = list(reversed(current["evoluciones"]))

    right_panel = card(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Column(
                            [
                                ft.Text(f"{current['nombre']}", size=22, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                ft.Text(f"DNI {current['dni']} · {current['edad']} años", size=12, color="#64748B"),
                            ],
                            spacing=2,
                        ),
                        pill(current["estado"], bg="#E8F5EE" if current["estado"] == "Activo" else "#FFF3DB"),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Row(
                    [pill(current["diagnostico_base"], bg="#E8EEF8"), pill(current["telefono"], bg="#EEF4FF"), pill(current["direccion"], bg="#F1F5F9")],
                    spacing=8,
                    wrap=True,
                ),
                ft.Column(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.Text("Historia Clínica", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Text("Resumen médico para uso en consulta.", size=12, color="#64748B"),
                                    ft.Text(f"Edad: {current['edad']}", size=12, color="#334155"),
                                    ft.Text(f"Teléfono: {current['telefono']}", size=12, color="#334155"),
                                    ft.Text(f"Dirección: {current['direccion']}", size=12, color="#334155"),
                                ],
                                spacing=6,
                            ),
                            padding=14,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Evoluciones", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Column(
                                        [timeline_item(format_date(item["fecha"]), item["profesional"], item["estado"], item["texto"], status="nota") for item in evolutions],
                                        spacing=10,
                                        scroll=ft.ScrollMode.AUTO,
                                        expand=True,
                                    ),
                                ],
                                spacing=8,
                            ),
                            padding=14,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Diagnósticos", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Column([ft.Text(f"• {item}", size=12, color="#334155") for item in current["diagnosticos"]], spacing=6),
                                ],
                                spacing=8,
                            ),
                            padding=14,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Resumen médico", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Text(current["diagnostico_base"], size=12, color="#334155"),
                                    ft.Text(f"Turnos registrados: {len(patient_appointments)}", size=12, color="#334155"),
                                ],
                                spacing=6,
                            ),
                            padding=14,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Turnos", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Column(
                                        [timeline_item(format_date(app["date"]), app["time"], app["location"], app["reason"], status=app["status"]) for app in patient_appointments],
                                        spacing=10,
                                        scroll=ft.ScrollMode.AUTO,
                                        expand=True,
                                    ),
                                ],
                                spacing=8,
                            ),
                            padding=14,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Datos personales", size=14, weight=ft.FontWeight.W_600, color="#0F172A"),
                                    ft.Text(f"DNI: {current['dni']}", size=12, color="#334155"),
                                    ft.Text(f"Edad: {current['edad']} años", size=12, color="#334155"),
                                    ft.Text(f"Teléfono: {current['telefono']}", size=12, color="#334155"),
                                    ft.Text(f"Dirección: {current['direccion']}", size=12, color="#334155"),
                                ],
                                spacing=6,
                            ),
                            padding=14,
                        ),
                    ],
                    spacing=12,
                    scroll=ft.ScrollMode.AUTO,
                    expand=True,
                ),
            ],
            spacing=14,
            expand=True,
        ),
        expand=True,
    )

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header("Pacientes", "Búsqueda funcional y detalle contextual persistente dentro de la sesión."),
                ft.Row(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.TextField(label="Buscar por nombre, apellido o DNI", prefix_icon=ft.Icons.SEARCH, value=state.get("patient_search", ""), on_change=on_search),
                                    ft.Text(f"{len(patients)} resultados", size=12, color="#64748B"),
                                    ft.Column(patient_tiles, spacing=10, scroll=ft.ScrollMode.AUTO, expand=True),
                                ],
                                spacing=12,
                                expand=True,
                            ),
                            width=360,
                        ),
                        right_panel,
                    ],
                    spacing=12,
                    expand=True,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )