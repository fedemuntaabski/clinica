from __future__ import annotations

from copy import deepcopy
from datetime import date, datetime, timedelta


TODAY = date.today()


PATIENTS = [
    {
        "id": 1,
        "nombre": "Juan Pérez",
        "dni": "31.245.889",
        "edad": 45,
        "telefono": "+54 11 5555-1201",
        "direccion": "Av. Santa Fe 1204",
        "diagnostico_base": "Lumbalgia mecánica",
        "estado": "Activo",
        "diagnosticos": ["Lumbalgia mecánica", "Contractura paravertebral"],
        "tratamientos": ["Kinesiología", "Analgesia pautada"],
        "evoluciones": [
            {"fecha": datetime(2026, 6, 13, 9, 0), "texto": "Evolución favorable. Disminuye dolor al movilizarse y mejora tolerancia a la sedestación.", "profesional": "Dra. Lucía Gómez", "estado": "Mejoría parcial"},
            {"fecha": datetime(2026, 6, 21, 9, 30), "texto": "Refiere rigidez matinal leve. Se ajustan ejercicios domiciliarios y pauta de analgesia.", "profesional": "Dra. Lucía Gómez", "estado": "Estable"},
        ],
    },
    {
        "id": 2,
        "nombre": "María Gómez",
        "dni": "29.908.144",
        "edad": 32,
        "telefono": "+54 11 5555-1258",
        "direccion": "Calle Perú 842",
        "diagnostico_base": "Cervicalgia postural",
        "estado": "Activo",
        "diagnosticos": ["Cervicalgia postural", "Cefalea tensional"],
        "tratamientos": ["Fisioterapia", "Higiene postural"],
        "evoluciones": [
            {"fecha": datetime(2026, 6, 16, 11, 0), "texto": "Persisten contracturas cervicales. Se indica pausas activas y ergonomía laboral.", "profesional": "Dra. Lucía Gómez", "estado": "Estable"},
            {"fecha": datetime(2026, 6, 24, 11, 30), "texto": "Mejora clínica con menor frecuencia de cefalea. Continúa plan de ejercicios.", "profesional": "Dra. Lucía Gómez", "estado": "Mejoría"},
        ],
    },
    {
        "id": 3,
        "nombre": "Carlos Díaz",
        "dni": "27.662.031",
        "edad": 54,
        "telefono": "+54 11 5555-1320",
        "direccion": "San Martín 1456",
        "diagnostico_base": "Control metabólico",
        "estado": "Recurrente",
        "diagnosticos": ["Síndrome metabólico", "Sobrepeso"],
        "tratamientos": ["Plan alimentario", "Actividad física"],
        "evoluciones": [{"fecha": datetime(2026, 6, 7, 18, 0), "texto": "Control general sin signos de alarma. Reforzar adherencia a dieta y caminatas.", "profesional": "Dra. Lucía Gómez", "estado": "Estable"}],
    },
    {
        "id": 4,
        "nombre": "Sofía Ramírez",
        "dni": "35.009.887",
        "edad": 28,
        "telefono": "+54 11 5555-1461",
        "direccion": "Juncal 1080",
        "diagnostico_base": "Dermatitis atópica",
        "estado": "Activo",
        "diagnosticos": ["Dermatitis atópica"],
        "tratamientos": ["Emolientes", "Corticoide tópico"],
        "evoluciones": [{"fecha": datetime(2026, 6, 18, 16, 0), "texto": "Disminuye prurito y eritema. Se mantiene tratamiento tópico con buena respuesta.", "profesional": "Dra. Lucía Gómez", "estado": "Mejoría"}],
    },
]


APPOINTMENTS = [
    {"id": 1, "date": TODAY, "time": "08:30", "patient_id": 1, "status": "confirmado", "location": "Consultorio 1", "phone": "+54 11 5555-1201", "reason": "Consulta lumbar"},
    {"id": 2, "date": TODAY, "time": "09:00", "patient_id": 2, "status": "pendiente", "location": "Consultorio 2", "phone": "+54 11 5555-1258", "reason": "Control cervical"},
    {"id": 3, "date": TODAY, "time": "09:30", "patient_id": 3, "status": "confirmado", "location": "Sala 3", "phone": "+54 11 5555-1320", "reason": "Seguimiento metabólico"},
    {"id": 4, "date": TODAY, "time": "10:00", "patient_id": None, "status": "disponible", "location": "Consultorio 1", "phone": "", "reason": "Bloque libre"},
    {"id": 5, "date": TODAY, "time": "10:30", "patient_id": 4, "status": "ausente", "location": "Consultorio 2", "phone": "+54 11 5555-1461", "reason": "Control dermatológico"},
    {"id": 6, "date": TODAY, "time": "11:00", "patient_id": 2, "status": "cancelado", "location": "Consultorio 1", "phone": "+54 11 5555-1258", "reason": "Reprogramado"},
    {"id": 7, "date": TODAY + timedelta(days=1), "time": "09:00", "patient_id": 3, "status": "pendiente", "location": "Sala 3", "phone": "+54 11 5555-1320", "reason": "Seguimiento"},
    {"id": 8, "date": TODAY - timedelta(days=1), "time": "11:00", "patient_id": 1, "status": "confirmado", "location": "Consultorio 1", "phone": "+54 11 5555-1201", "reason": "Consulta previa"},
]


def create_state():
    return {
        "patients": deepcopy(PATIENTS),
        "appointments": deepcopy(APPOINTMENTS),
        "selected_patient_id": 1,
        "selected_day": TODAY,
        "selected_appointment_id": 1,
        "patient_search": "",
        "agenda_mode": "día",
        "stats_period": "semana",
        "ai_result": "",
    }


def patient_by_id(state, patient_id):
    return next((patient for patient in state["patients"] if patient["id"] == patient_id), None)


def selected_patient(state):
    return patient_by_id(state, state.get("selected_patient_id"))


def filtered_patients(state):
    query = state.get("patient_search", "").strip().lower()
    if not query:
        return state["patients"]
    result = []
    for patient in state["patients"]:
        haystack = f"{patient['nombre']} {patient['dni']} {patient['diagnostico_base']}".lower()
        if query in haystack:
            result.append(patient)
    return result


def appointments_for_date(state, target_date):
    return [appointment for appointment in state["appointments"] if appointment["date"] == target_date]


def appointments_for_patient(state, patient_id):
    return [appointment for appointment in state["appointments"] if appointment.get("patient_id") == patient_id]


def appointments_for_period(state, period):
    anchor = state["selected_day"]
    if period == "día":
        start = end = anchor
    elif period == "mes":
        start = anchor - timedelta(days=15)
        end = anchor + timedelta(days=15)
    else:
        start = anchor - timedelta(days=3)
        end = anchor + timedelta(days=3)
    return [appointment for appointment in state["appointments"] if start <= appointment["date"] <= end]


def format_date(value):
    return value.strftime("%d/%m/%Y")


def weekday_label(value):
    labels = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    return labels[value.weekday()]


def compute_dashboard(state):
    appointments = appointments_for_date(state, state["selected_day"])
    total = len(appointments)
    attended = len([item for item in appointments if item["status"] == "confirmado"])
    absent = len([item for item in appointments if item["status"] == "ausente"])
    pending = len([item for item in appointments if item["status"] == "pendiente"])
    confirmed = len([item for item in appointments if item["status"] == "confirmado"])
    active_patients = len([patient for patient in state["patients"] if patient["estado"] in {"Activo", "Recurrente"}])
    return {
        "appointments": appointments,
        "total": total,
        "attended": attended,
        "absent": absent,
        "pending": pending,
        "confirmed": confirmed,
        "active_patients": active_patients,
    }


def top_counter(items, field):
    counts = {}
    for item in items:
        for value in item.get(field, []):
            counts[value] = counts.get(value, 0) + 1
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))[:5]


def build_ai_evolution(patient):
    if not patient:
        return ""
    previous = patient["evoluciones"][-1]["texto"] if patient["evoluciones"] else "Sin evolución previa"
    return (
        f"Paciente {patient['nombre']} con seguimiento clínico estable. "
        f"Se redacta evolución formal con lenguaje profesional, revisando adherencia terapéutica y evolución funcional. "
        f"Resumen previo: {previous}"
    )