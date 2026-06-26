from datetime import timedelta

import flet as ft

from vistas.mock_data import compute_dashboard, format_date, patient_by_id, weekday_label
from vistas.ui_common import card, metric_card, pill, section_header


def dashboard_view(page: ft.Page, state, refresh):
    metrics = compute_dashboard(state)
    selected_day = state["selected_day"]

    def shift_day(delta):
        state["selected_day"] = state["selected_day"] + timedelta(days=delta)
        refresh()

    def set_today(e):
        state["selected_day"] = __import__("datetime").date.today()
        refresh()

    cards = []
    for appointment in sorted(metrics["appointments"], key=lambda item: item["time"]):
        patient = patient_by_id(state, appointment["patient_id"])
        cards.append(
            card(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Text(appointment["time"], size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                pill(appointment["status"], bg={"confirmado": "#E8F5EE", "pendiente": "#FFF3DB", "ausente": "#FDE7E7", "cancelado": "#ECECF4", "disponible": "#E8F0FF"}.get(appointment["status"], "#E8EEF8")),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        ft.Text(patient["nombre"] if patient else "Bloque libre", size=14, weight=ft.FontWeight.W_600, color="#1E293B"),
                        ft.Text(appointment.get("phone") or "Sin teléfono", size=11, color="#64748B"),
                        ft.Text(appointment.get("location") or "Sin lugar", size=11, color="#475569"),
                    ],
                    spacing=5,
                ),
                padding=14,
                bgcolor="#F8FAFC" if appointment["id"] == state.get("selected_appointment_id") else "#FFFFFF",
                border_color="#93C5FD" if appointment["id"] == state.get("selected_appointment_id") else "#E3EAF2",
            )
        )

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header(
                    "Dashboard clínico",
                    f"Resumen operativo del {weekday_label(selected_day)} {format_date(selected_day)}",
                    trailing=ft.Row(
                        [
                            ft.IconButton(icon=ft.Icons.CHEVRON_LEFT, on_click=lambda e: shift_day(-1)),
                            ft.Container(content=ft.Text(format_date(selected_day), weight=ft.FontWeight.BOLD, color="#0F172A"), padding=ft.Padding(left=14, top=10, right=14, bottom=10), bgcolor="#FFFFFF", border_radius=12, border=ft.border.Border(left=ft.border.BorderSide(1, "#E3EAF2"), top=ft.border.BorderSide(1, "#E3EAF2"), right=ft.border.BorderSide(1, "#E3EAF2"), bottom=ft.border.BorderSide(1, "#E3EAF2"))),
                            ft.IconButton(icon=ft.Icons.CHEVRON_RIGHT, on_click=lambda e: shift_day(1)),
                            ft.TextButton("Hoy", on_click=set_today),
                        ],
                        spacing=6,
                    ),
                ),
                ft.Row(
                    [
                        metric_card("Turnos del día", metrics["total"], "Agenda operativa", "#2563EB"),
                        metric_card("Atendidos", metrics["attended"], "Confirmados/completados", "#16A34A"),
                        metric_card("Ausentes", metrics["absent"], "No presentados", "#DC2626"),
                        metric_card("Pacientes activos", metrics["active_patients"], "Base clínica activa", "#7C3AED"),
                    ],
                    spacing=12,
                ),
                ft.Row(
                    [
                        card(
                            ft.Column(
                                [
                                    ft.Row([ft.Text("Agenda del día", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), pill("lectura rápida")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Text("Bloques ordenados por horario con visual clínica realista.", size=12, color="#64748B"),
                                    ft.Column(cards, spacing=10, scroll=ft.ScrollMode.AUTO, expand=True),
                                ],
                                spacing=10,
                                expand=True,
                            ),
                            expand=True,
                        ),
                        card(
                            ft.Column(
                                [
                                    ft.Text("Resumen operativo", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                                    ft.Divider(height=1, color="#E3EAF2"),
                                    ft.Row([ft.Text("Confirmados", color="#475569"), ft.Text(str(metrics["confirmed"]), weight=ft.FontWeight.BOLD, color="#0F172A")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Row([ft.Text("Pendientes", color="#475569"), ft.Text(str(metrics["pending"]), weight=ft.FontWeight.BOLD, color="#0F172A")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Row([ft.Text("Atendidos", color="#475569"), ft.Text(str(metrics["attended"]), weight=ft.FontWeight.BOLD, color="#0F172A")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Row([ft.Text("Ausentes", color="#475569"), ft.Text(str(metrics["absent"]), weight=ft.FontWeight.BOLD, color="#0F172A")], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                    ft.Divider(height=1, color="#E3EAF2"),
                                    ft.Text("Panel de control orientado a consulta privada: lectura clara, estados visibles y contexto operativo.", size=12, color="#334155"),
                                ],
                                spacing=10,
                            ),
                            width=360,
                        ),
                    ],
                    spacing=12,
                    expand=True,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )