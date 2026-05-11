import logging
from datetime import datetime
from exceptions import ReservaError, SoftwareFJError

# Configuración de Logs
logging.basicConfig(
    filename='software_fj.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class Reserva:
    def __init__(self, cliente, servicio, cantidad):
        self.id_reserva = f"RES-{datetime.now().strftime('%f')}"
        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad

    def procesar(self, descuento_aplicado=0.0):
        try:
            if self.cantidad <= 0:
                raise ReservaError("La cantidad debe ser mayor a cero.")
            
            total = self.servicio.calcular_precio_final(self.cantidad, descuento=descuento_aplicado)
            
            logging.info(f"ÉXITO: {self.id_reserva} | Cliente: {self.cliente.nombre} | Total: ${total}")
            return total
            
        except SoftwareFJError as e:
            logging.error(f"FALLO: {self.id_reserva} | Motivo: {str(e)}")
            raise  # Re-lanzamos para que main lo capture