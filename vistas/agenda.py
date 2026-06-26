from datetime import timedelta

import flet as ft

from vistas.mock_data import appointments_for_date, format_date, patient_by_id, selected_patient as get_selected_patient
from vistas.ui_common import card, pill, section_header


def agenda_view(page: ft.Page, state, refresh):
    def shift_day(delta):
        state["selected_day"] = state["selected_day"] + timedelta(days=delta)
        refresh()

    def set_mode(mode):
        state["agenda_mode"] = mode
        refresh()

    def select_appointment(appointment_id):
        state["selected_appointment_id"] = appointment_id
        refresh()

    def update_status(status):
        appointment = next((item for item in state["appointments"] if item["id"] == state.get("selected_appointment_id")), None)
        if appointment:
            appointment["status"] = status
            refresh()

    def reprogram_half_hour(e):
        appointment = next((item for item in state["appointments"] if item["id"] == state.get("selected_appointment_id")), None)
        if not appointment:
            return
        hour, minute = map(int, appointment["time"].split(":"))
        minute += 30
        if minute >= 60:
            hour += 1
            minute -= 60
        appointment["time"] = f"{hour:02d}:{minute:02d}"
        refresh()

    def slot_color(status):
        return {
            "confirmado": "#E8F5EE",
            "pendiente": "#FFF3DB",
            "ausente": "#FDE7E7",
            "cancelado": "#ECECF4",
            "disponible": "#F8FAFC",
        }.get(status, "#F8FAFC")

    day_appointments = sorted(appointments_for_date(state, state["selected_day"]), key=lambda item: item["time"])
    appointment_map = {item["time"]: item for item in day_appointments}
    slots = []
    for hour in range(8, 20):
        for minute in (0, 30):
            time_label = f"{hour:02d}:{minute:02d}"
            appointment = appointment_map.get(time_label)
            if appointment:
                patient = patient_by_id(state, appointment.get("patient_id"))
                patient_name = patient["nombre"] if patient else "Bloque libre"
                patient_dni = patient["dni"] if patient else "Sin DNI"
                slots.append(
                    card(
                        ft.Row(
                            [
                                ft.Container(width=86, content=ft.Text(time_label, size=12, weight=ft.FontWeight.BOLD, color="#0F172A")),
                                ft.Column(
                                    [
                                        ft.Row([ft.Text(patient_name, size=13, weight=ft.FontWeight.W_600, color="#0F172A"), pill(appointment["status"])], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                                        ft.Text(f"DNI {patient_dni}  ·  {appointment.get('phone') or 'Sin teléfono'}", size=11, color="#475569"),
                                        ft.Text(f"{appointment.get('location')}  ·  {appointment.get('reason')}", size=11, color="#64748B"),
                                    ],
                                    spacing=3,
                                    expand=True,
                                ),
                            ],
                            spacing=12,
                        ),
                        padding=14,
                        bgcolor=slot_color(appointment["status"]),
                        border_color="#93C5FD" if appointment["id"] == state.get("selected_appointment_id") else "#E3EAF2",
                        on_click=lambda e, appointment_id=appointment["id"]: select_appointment(appointment_id),
                    )
                )
            else:
                slots.append(
                    card(
                        ft.Row(
                            [
                                ft.Container(width=86, content=ft.Text(time_label, size=12, weight=ft.FontWeight.BOLD, color="#64748B")),
                                ft.Text("Disponible", size=12, color="#94A3B8"),
                            ]
                        ),
                        padding=14,
                        bgcolor="#FFFFFF",
                    )
                )

    selected_appointment = next((item for item in state["appointments"] if item["id"] == state.get("selected_appointment_id")), None)
    current_patient = get_selected_patient(state)

    details = card(
        ft.Column(
            [
                ft.Text("Detalle del turno", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"),
                ft.Text("Click sobre un bloque para abrir la ficha operativa.", size=12, color="#64748B"),
                ft.Divider(height=1, color="#E3EAF2"),
                ft.Text(selected_appointment["time"] if selected_appointment else "Sin selección", size=24, weight=ft.FontWeight.BOLD, color="#0F172A"),
                ft.Text(f"Paciente: {current_patient['nombre']}" if current_patient and selected_appointment and selected_appointment.get("patient_id") else "Paciente: -", size=12, color="#334155"),
                ft.Text(f"DNI: {current_patient['dni']}" if current_patient and selected_appointment and selected_appointment.get("patient_id") else "DNI: -", size=12, color="#334155"),
                ft.Text(f"Teléfono: {selected_appointment['phone']}" if selected_appointment else "Teléfono: -", size=12, color="#334155"),
                ft.Text(f"Lugar: {selected_appointment['location']}" if selected_appointment else "Lugar: -", size=12, color="#334155"),
                ft.Text(f"Motivo: {selected_appointment['reason']}" if selected_appointment else "Motivo: -", size=12, color="#334155"),
                ft.Row([ft.ElevatedButton("Confirmado", on_click=lambda e: update_status("confirmado")), ft.OutlinedButton("Pendiente", on_click=lambda e: update_status("pendiente"))], spacing=8, wrap=True),
                ft.Row([ft.OutlinedButton("Ausente", on_click=lambda e: update_status("ausente")), ft.OutlinedButton("Cancelado", on_click=lambda e: update_status("cancelado")), ft.TextButton("Reprogramar +30m", on_click=reprogram_half_hour)], spacing=8, wrap=True),
            ],
            spacing=10,
        ),
        width=330,
    )

    return ft.Container(
        expand=True,
        padding=24,
        content=ft.Column(
            [
                section_header(
                    "Agenda médica",
                    f"Calendario clínico del {format_date(state['selected_day'])}",
                    trailing=ft.Row(
                        [
                            pill("08:00 - 20:00", bg="#E8EEF8"),
                            ft.IconButton(icon=ft.Icons.CHEVRON_LEFT, on_click=lambda e: shift_day(-1)),
                            ft.Container(content=ft.Text(format_date(state["selected_day"]), weight=ft.FontWeight.BOLD, color="#0F172A"), padding=ft.Padding(left=14, top=10, right=14, bottom=10), bgcolor="#FFFFFF", border_radius=12, border=ft.border.Border(left=ft.border.BorderSide(1, "#E3EAF2"), top=ft.border.BorderSide(1, "#E3EAF2"), right=ft.border.BorderSide(1, "#E3EAF2"), bottom=ft.border.BorderSide(1, "#E3EAF2"))),
                            ft.IconButton(icon=ft.Icons.CHEVRON_RIGHT, on_click=lambda e: shift_day(1)),
                        ],
                        spacing=6,
                    ),
                ),
                ft.Row(
                    [
                        card(ft.Column([ft.Text("Vista", size=12, color="#64748B"), ft.Row([ft.TextButton("Día", on_click=lambda e: set_mode("día")), ft.TextButton("Semana", on_click=lambda e: set_mode("semana"))], spacing=4)], spacing=6), padding=14),
                        card(ft.Column([ft.Text("Turnos del día", size=12, color="#64748B"), ft.Text(str(len(day_appointments)), size=22, weight=ft.FontWeight.BOLD, color="#0F172A")], spacing=4), padding=14),
                        card(ft.Column([ft.Text("Paciente seleccionado", size=12, color="#64748B"), ft.Text((current_patient['nombre'] if current_patient else "Ninguno"), size=18, weight=ft.FontWeight.BOLD, color="#0F172A")], spacing=4), padding=14),
                    ],
                    spacing=12,
                ),
                ft.Row(
                    [
                        card(ft.Column([ft.Text("Bloques del día", size=18, weight=ft.FontWeight.BOLD, color="#0F172A"), ft.Column(slots, spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)], spacing=10), expand=True),
                        details,
                    ],
                    spacing=12,
                    expand=True,
                ),
            ],
            spacing=16,
            expand=True,
        ),
    )