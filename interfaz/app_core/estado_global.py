class EstadoGlobal:
    """
    Guarda el estado compartido de la app clínica.
    """

    def __init__(self):
        self.usuario_actual = None
        self.paciente_seleccionado = None
        self.turno_activo = None


# instancia global única
estado_app = EstadoGlobal()