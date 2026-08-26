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
