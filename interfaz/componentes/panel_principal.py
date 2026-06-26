from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class PanelPrincipal(BoxLayout):

    def __init__(self, nav, **kwargs):
        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.size_hint_x = 0.25
        self.nav = nav

        self.add_widget(Label(text="Sistema Clínico", size_hint_y=None, height=60))

        self.add_widget(self.boton("Inicio", "inicio"))
        self.add_widget(self.boton("Pacientes", "pacientes"))
        self.add_widget(self.boton("Turnos", "turnos"))
        self.add_widget(self.boton("Estadísticas", "estadisticas"))

    def boton(self, texto, pantalla):
        btn = Button(text=texto, size_hint_y=None, height=50)
        btn.bind(on_press=lambda x: self.nav.ir(pantalla))
        return btn