#Ejercicio 11: GestorTickets.tickets_por_tecnico()
#usamos las class de los ejercicios anteriores

class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def describir(self):
        return f"{self.nombre} ({self.correo})"


class Tecnico(Usuario):
    def __init__(self, nombre, correo, especialidad):
        super().__init__(nombre, correo)
        self.especialidad = especialidad

    def describir(self):
        return f"{super().describir()} - Tecnico en {self.especialidad}"


class Ticket:
    def __init__(self, ticket_id, descripcion):
        self.ticket_id = ticket_id
        self.descripcion = descripcion
        self.comentarios = []
        self.tecnico_asignado = None
        self.estado = "ABIERTO"

    def asignar_tecnico(self, tecnico):
        self.tecnico_asignado = tecnico
        self.estado = "EN_PROCESO"


#Ejercicio 11

class GestorTickets:
    def __init__(self):
        self._tickets = []

    def registrar_ticket(self, t):
        self._tickets.append(t)

    def tickets_por_tecnico(self, tec):
        res = []
        for t in self._tickets:
            if t.tecnico_asignado is tec:
                res.append(t)
        return res


if __name__ == "__main__":
    # Creamos técnicos reales
    tec_luis = Tecnico("Luis Perez", "luis@umg.edu.gt", "Redes")
    tec_juan = Tecnico("Juan Gomez", "juan@umg.edu.gt", "Sistemas")
    
    # Creamos tickets reales
    t1 = Ticket(1, "Falla de switch")
    t2 = Ticket(2, "Formatear equipo")
    t3 = Ticket(3, "Configurar router")
    
    # Asignamos
    t1.asignar_tecnico(tec_luis)
    t2.asignar_tecnico(tec_juan)
    t3.asignar_tecnico(tec_luis)
    
    # Registramos en el gestor
    gestor = GestorTickets()
    gestor.registrar_ticket(t1)
    gestor.registrar_ticket(t2)
    gestor.registrar_ticket(t3)
    
    # Probamos el filtro
    mis_tickets = gestor.tickets_por_tecnico(tec_luis)
    
    print("Tickets de LUIS")
    for tk in mis_tickets:
        print(f"Ticket ID: {tk.ticket_id} - {tk.descripcion}")
