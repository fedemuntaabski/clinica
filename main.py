from kivy.app import App
from interfaz.app_core.constructor_app import construir_app


class SistemaClinico(App):

    def build(self):
        self.title = "Sistema Clínico"
        return construir_app()


if __name__ == "__main__":
    SistemaClinico().run()