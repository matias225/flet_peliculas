class Resultado:
    def __init__(self, exito, mensaje=None, datos=None):
        self.exito = exito
        self.mensaje = mensaje
        self.datos = datos

    @classmethod
    def exito_resultado(cls, mensaje=None, datos=None):
        return cls(
            True,
            mensaje,
            datos,
        )

    @classmethod
    def error(cls, mensaje):
        return cls(False, mensaje)
