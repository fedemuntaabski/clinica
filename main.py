from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from interfaz.pantallas.inicio import PantallaInicio


class SistemaClinico(App):

    def build(self):
        self.title = "Sistema Clínico"

        sm = ScreenManager()

        # Registrar pantallas
        sm.add_widget(PantallaInicio(name="inicio"))

        # pantalla inicial
        sm.current = "inicio"

        return sm


if __name__ == "__main__":
    SistemaClinico().run()