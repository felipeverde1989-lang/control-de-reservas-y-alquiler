from abc import ABC, abstractmethod
from exceptions import ClienteInvalidoError, ServicioError

class EntidadBase(ABC):
    def __init__(self, id_entidad):
        self._id_entidad = id_entidad  # Atributo protegido

class Cliente(EntidadBase):
    def __init__(self, id_cliente, nombre, email):
        super().__init__(id_cliente)
        self.nombre = nombre
        self.__email = email  # Encapsulamiento: Atributo privado
        self._validar_datos()

    def _validar_datos(self):
        if "@" not in self.__email or "." not in self.__email:
            raise ClienteInvalidoError(f"Formato de email inválido: {self.__email}")
        if len(self.nombre) < 3:
            raise ClienteInvalidoError("El nombre debe ser mayor a 2 caracteres.")

    @property
    def email(self):
        return self.__email

class Servicio(EntidadBase, ABC):
    def __init__(self, id_servicio, nombre, precio_base):
        super().__init__(id_servicio)
        if precio_base <= 0:
            raise ServicioError(f"El precio de '{nombre}' debe ser positivo.")
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo_base(self, cantidad):
        """Polimorfismo: cada hijo calcula su costo de forma distinta."""
        pass

    # MÉTODO SOBRECARGADO (Simulado con parámetros opcionales)
    def calcular_precio_final(self, cantidad, impuesto=0.19, descuento=0.0):
        neto = self.calcular_costo_base(cantidad)
        total = (neto * (1 + impuesto)) - descuento
        if total < 0:
            raise ServicioError("Cálculo inconsistente: El descuento supera al total.")
        return round(total, 2)

# --- Clases Derivadas ---

class ReservaSalas(Servicio):
    def calcular_costo_base(self, horas):
        return self.precio_base * horas

class AlquilerEquipo(Servicio):
    def calcular_costo_base(self, dias):
        return self.precio_base * dias

class AsesoriaEspecializada(Servicio):
    def __init__(self, id_servicio, nombre, precio_base, nivel="Junior"):
        super().__init__(id_servicio, nombre, precio_base)
        self.nivel = nivel.upper()

    def calcular_costo_base(self, sesiones):
        mult = 1.5 if self.nivel == "SENIOR" else 1.0
        return (self.precio_base * sesiones) * mult