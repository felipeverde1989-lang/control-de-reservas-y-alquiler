from abc import ABC, abstractmethod
import logging

# 1. Configuración de Log (Persistencia de errores)
logging.basicConfig(filename='software_fj.log', level=logging.INFO, format='%(asctime)s - %(message)s')

class SoftwareFJError(Exception):
    """Clase base"""
    pass
class ServicioError(SoftwareFJError):
    """Error en datos de servicio"""
    pass

# 2. Clase Abstracta con "Sobrecarga" y Abstracción
class Servicio(ABC):
    def __init__(self, id_servicio, nombre, precio_base):
        if precio_base < 0:
            raise ServicioError(f"Precio negativo en {nombre}")
        self.id_servicio = id_servicio
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad):
        """Obligatorio para hijos"""
        pass

    # Método "Sobrecargado" centralizado
    def calcular_costo_final(self, cantidad, impuesto=0.0, descuento=0.0):
        try:
            neto = self.calcular_costo(cantidad)
            total = (neto * (1 + impuesto)) - descuento
            if total < 0: raise ServicioError("Descuento excede el costo.")
            return round(total, 2)
        except Exception as e:
            logging.error(f"Fallo en cálculo final: {e}")
            raise

# 3. Ejemplo de Clase Derivada Modular
class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias):
        if dias <= 0: raise ServicioError("Días deben ser > 0")
        return self.precio_base * dias

# 4. Clase Reserva (La que une todo)
class Reserva:
    def __init__(self, cliente, servicio, cantidad):
        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad

    def generar_recibo(self):
        try:
            # Aquí aplicamos el polimorfismo y la sobrecarga
            total = self.servicio.calcular_costo_final(self.cantidad, impuesto=0.19)
            print(f"RECIBO: {self.cliente} - {self.servicio.nombre} - Total: ${total}")
        except SoftwareFJError as e:
            logging.warning(f"Reserva fallida para {self.cliente}: {e}")
            print(f"No se pudo procesar la reserva: {e}")