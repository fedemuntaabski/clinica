from kivy.uix.screenmanager import ScreenManager
from kivy.uix.boxlayout import BoxLayout

from interfaz.pantallas.inicio import PantallaInicio
from interfaz.pantallas.pacientes import PantallaPacientes
from interfaz.pantallas.turnos import PantallaTurnos
from interfaz.pantallas.estadisticas import PantallaEstadisticas

from interfaz.componentes.panel_principal import PanelPrincipal
from interfaz.app_core.gestor_navegacion import GestorNavegacion


def construir_app():
    sm = ScreenManager()

    sm.add_widget(PantallaInicio(name="inicio"))
    sm.add_widget(PantallaPacientes(name="pacientes"))
    sm.add_widget(PantallaTurnos(name="turnos"))
    sm.add_widget(PantallaEstadisticas(name="estadisticas"))

    sm.current = "inicio"

    nav = GestorNavegacion(sm)

    root = BoxLayout(orientation="horizontal")

    panel = PanelPrincipal(nav)

    root.add_widget(panel)
    root.add_widget(sm)

    return root