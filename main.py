from models import Cliente, ReservaSalas, AlquilerEquipo, AsesoriaEspecializada
from logic import Reserva
from exceptions import SoftwareFJError

def ejecutar_pruebas():
    print("=== SOFTWARE FJ: INICIO DE SIMULACIÓN ===\n")
    
    # Catálogo previo
    salas = ReservaSalas("S1", "Sala VIP", 100)
    equipos = AlquilerEquipo("E1", "Laptop Pro", 50)
    asesoria = AsesoriaEspecializada("A1", "Consultoría Software", 200, "Senior")

    # Lista de 10 casos (Válidos e Inválidos)
    casos = [
        ("Juan", "juan@test.com", salas, 5, 0),         # 1. OK
        ("Ma", "ma@test.com", equipos, 2, 0),           # 2. Error: Nombre corto
        ("Pedro", "pedro_sin_punto@com", salas, 3, 0),  # 3. Error: Email inválido
        ("Luis", "luis@test.com", asesoria, 10, 50),    # 4. OK (Asesoría Senior)
        ("Ana", "ana@test.com", equipos, -1, 0),        # 5. Error: Cantidad negativa
        ("Gaby", "gaby@test.com", salas, 2, 5000),      # 6. Error: Descuento excesivo
        ("Oscar", "oscar@test.com", equipos, 4, 10),    # 7. OK
        ("Elena", "elena@test.com", asesoria, 1, 0),    # 8. OK
        ("Rosa", "rosa@test.com", salas, 0, 0),         # 9. Error: Cantidad cero
        ("Beto", "beto@test.com", equipos, 1, 5),       # 10. OK
    ]

    for i, (nombre, email, servicio, cant, dto) in enumerate(casos, 1):
        print(f"Operación {i}: {nombre}")
        try:
            # Bloque Try-Except-Else-Finally
            cliente = Cliente(i, nombre, email)
            reserva = Reserva(cliente, servicio, cant)
            total = reserva.procesar(dto)
        except SoftwareFJError as e:
            print(f"  [X] ERROR CONTROLADO: {e}")
        except Exception as e:
            print(f"  [!] ERROR INESPERADO: {e}")
        else:
            print(f"  [V] RESERVA CONFIRMADA: ${total}")
        finally:
            print("-" * 40)

if __name__ == "__main__":
    ejecutar_pruebas()