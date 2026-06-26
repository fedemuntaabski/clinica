class GestorNavegacion:

    def __init__(self, screen_manager):
        self.sm = screen_manager

    def ir(self, pantalla):
        self.sm.current = pantalla