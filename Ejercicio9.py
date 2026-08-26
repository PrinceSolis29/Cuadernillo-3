#Ejercicio 9: Ticket.asignar_tecnico() — agregación Ticket–Tecnico
# Clase ticket modificada
class Ticket:
    def __init__(self, ticket_id, descripcion):
        self.ticket_id = ticket_id
        self.descripcion = descripcion
        self.comentarios = []
        
        # Ejercicio 9
        self.tecnico_asignado = None
        self.estado = "ABIERTO" # Estado inicial por defecto

    # Asignacion
    def asignar_tecnico(self, tecnico):
        self.tecnico_asignado = tecnico
        self.estado = "EN_PROCESO" # Cambia automáticamente

if __name__ == "__main__":
    # Estructura básica de un tecnico
    class TecnicoDummy:
        def __init__(self, nombre):
            self.nombre = nombre

    # daos de tecnico
    tecnico_luis = TecnicoDummy("Luis Perez")
    ticket_falla = Ticket(202, "Falla en el laboratorio de computación")
    tecnico_juan = TecnicoDummy("Juan Perez")
    ticket_falla2 = Ticket(203,"Falla de impresiones")

    print("sin asignar")
    print("Técnico asignado:", ticket_falla.tecnico_asignado)
    print("Estado del ticket:", ticket_falla.estado)

    ticket_falla.asignar_tecnico(tecnico_luis)
    ticket_falla2.asignar_tecnico(tecnico_juan)

    print("\nAsignado")
    print("Técnico asignado:", ticket_falla.tecnico_asignado.nombre)
    print("Estado del ticket:", ticket_falla.estado)
    

    print("\nAsignado")
    print("Técnico asignado:", ticket_falla2.tecnico_asignado.nombre)
    print("Estado del ticket:", ticket_falla2.estado)