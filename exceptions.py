class SoftwareFJError(Exception):
    """Clase base para cualquier error en el sistema Software FJ."""
    pass

class ClienteInvalidoError(SoftwareFJError):
    """Se lanza cuando los datos del cliente no cumplen las reglas de negocio."""
    pass

class ServicioError(SoftwareFJError):
    """Se lanza ante errores en parámetros de servicios o cálculos inconsistentes."""
    pass

class ReservaError(SoftwareFJError):
    """Se lanza cuando una reserva no puede ser procesada por datos inválidos."""
    pass