from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label

class PantallaEstadisticas(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_widget(Label(text="Estadísticas"))