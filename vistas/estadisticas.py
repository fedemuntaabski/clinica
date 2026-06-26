import flet as ft

from vistas.mock_data import appointments_for_period, compute_dashboard, top_counter
from vistas.ui_common import card, metric_card, pill, section_header


def estadisticas_view(page: ft.Page, state, refresh):
    period = state.get("stats_period", "semana")
    appointments = appointments_for_period(state, period)
    diagnostics = top_counter(state["patients"], "diagnosticos")
    treatments = top_counter(state["patients"], "tratamientos")
    reasons = top_counter([{ "diagnosticos": [appointment["reason"]] } for appointment in appointments], "diagnosticos")
    total = max(1, len(appointments))

    def set_period(value):
        state["stats_period"] = value
        refresh()

    attended = len([item for item in appointments if item["status"] == "confirmado"])
    absent = len([item for item in appointments if item["status"] == "ausente"])
    canceled = len([item for item in appointments if item["status"] == "cancelado"])
    active_patients = len([patient for patient in state["patients"] if patient["estado"] in {"Activo", "Recurrente"}])
    new_patients = len([patient for patient in state["patients"] if patient["estado"] == "Nuevo"])
    recurrent_patients = len([patient for patient in state["patients"] if patient["estado"] == "Recurrente"])

    def bar(title, value, max_value, color):
        return card(
            ft.Column(
                [
                    ft.Row([ft.Text(title, size=12, color="#475569"), ft.Text(str(value), weight=ft.FontWeight.BOLD, color="#0F172A")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                    ft.ProgressBar(value=value / max_value if max_value else 0, color=color, bgcolor="#E3EAF2"),
                ],
                spacing=6,
            ),
            padding=14,
        )

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header(
                    "Estadísticas operativas",
                    "Panel analítico de lectura rápida con datos mock y foco clínico.",
                    trailing=ft.Row([ft.TextButton("Día", on_click=lambda e: set_period("día")), ft.TextButton("Semana", on_click=lambda e: set_period("semana")), ft.TextButton("Mes", on_click=lambda e: set_period("mes")), pill(period.upper(), bg="#E8EEF8")], spacing=6),
                ),
                ft.Row([metric_card("Total de turnos", len(appointments), "Período seleccionado", "#2563EB"), metric_card("Atendidos", attended, "Turnos confirmados/completados", "#16A34A"), metric_card("Ausentes", absent, "No presentados", "#DC2626"), metric_card("Cancelados", canceled, "Reprogramados o dados de baja", "#64748B")], spacing=12),
                ft.Row([metric_card("Pacientes activos", active_patients, "Base clínica en seguimiento", "#7C3AED"), metric_card("Pacientes nuevos", new_patients, "Ingresos recientes", "#0EA5E9"), metric_card("Pacientes recurrentes", recurrent_patients, "Retorno a consulta", "#10B981"), metric_card("Motivos frecuentes", len(reasons), "Top motivos del período", "#F59E0B")], spacing=12),
                ft.Row(
                    [
                        card(ft.Column([ft.Text("Operativa", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), bar("Atendidos", attended, total, "#16A34A"), bar("Ausentes", absent, total, "#DC2626"), bar("Cancelados", canceled, total, "#64748B")], spacing=10), expand=True),
                        card(ft.Column([ft.Text("Diagnósticos más frecuentes", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), ft.Column([bar(name, count, len(state["patients"]), "#2563EB") for name, count in diagnostics], spacing=10)], spacing=10), expand=True),
                    ],
                    spacing=12,
                    expand=True,
                ),
                ft.Row(
                    [
                        card(ft.Column([ft.Text("Motivos de consulta", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), ft.Column([bar(name, count, total, "#7C3AED") for name, count in reasons[:5]], spacing=10)], spacing=10), expand=True),
                        card(ft.Column([ft.Text("Tratamientos más registrados", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), ft.Column([bar(name, count, len(state["patients"]), "#10B981") for name, count in treatments], spacing=10)], spacing=10), expand=True),
                    ],
                    spacing=12,
                    expand=True,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )