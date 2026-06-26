from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


class PantallaTurnos(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation="vertical")

        layout.add_widget(Button(text="Calendario (placeholder)"))
        layout.add_widget(Button(text="Crear turno"))
        layout.add_widget(Button(text="Ver turnos del día"))

        self.add_widget(layout)