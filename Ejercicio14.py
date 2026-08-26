# Ejercicio 14: Integrar asignación de técnico al menú
#clases anteriores

# ==========================================
# REQUISITOS PREVIOS (CLASES BASE)
# ==========================================

class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo


class Tecnico(Usuario):
    def __init__(self, nombre, correo, especialidad):
        super().__init__(nombre, correo)
        self.especialidad = especialidad


class Ticket:
    def __init__(self, ticket_id, descripcion):
        self.ticket_id = ticket_id
        self.descripcion = descripcion
        self.tecnico_asignado = None
        self.estado = "ABIERTO"

    def asignar_tecnico(self, tecnico):
        self.tecnico_asignado = tecnico
        self.estado = "EN_PROCESO"


class GestorTickets:
    def __init__(self):
        self._tickets = []

    def registrar_ticket(self, t):
        self._tickets.append(t)


class GestorUsuarios:
    def __init__(self):
        self._usuarios = []

    def registrar_usuario(self, usr):
        self._usuarios.append(usr)

    def buscar_por_correo(self, c):
        for u in self._usuarios:
            if u.correo == c:
                return u
        return None


#codigo ejercicio 14

def integrar_asignacion_menu(gestor_tk, gestor_usr):
    print("\n--- ASIGNACIÓN DE SOPORTE ---")
    
    try:
        id_t = int(input("Id del ticket: "))
    except ValueError:
        print("Error: Id no es un numero entero.")
        return

    tk = None
    for t in gestor_tk._tickets:
        if t.ticket_id == id_t:
            tk = t
            break

    correo_t = input("Correo del tecnico: ")
    tec = gestor_usr.buscar_por_correo(correo_t)

    # Validación Caso 2
    if tk is None or tec is None:
        print("Error: El ticket o el tecnico no existen.")
        return

    # Ejecución Caso 1 probar con 101
    tk.asignar_tecnico(tec)
    print("¡Exito al asignar!")
    print(f"Estado actual: {tk.estado}")

if __name__ == "__main__":
    # Creamos un gestor de usuarios con un técnico real
    g_usr = GestorUsuarios()
    tec_real = Tecnico("Luis Perez", "luis@miumg.edu.gt", "Redes")
    g_usr.registrar_usuario(tec_real)

    # Creamos un gestor de tickets con un ticket real (ID: 101)
    g_tk = GestorTickets()
    tk_real = Ticket(101, "Falla de internet")
    g_tk.registrar_ticket(tk_real)

    # Lanzamos el menú para que pruebes los casos de tu guía
    print("DATOS DISPONIBLES EN EL SISTEMA EN ESTE MOMENTO:")
    print("-> Ticket ID existente: 101")
    print("-> Correo de técnico existente: luis@umg.edu.gt\n")

    # Ejecución interactiva
    integrar_asignacion_menu(g_tk, g_usr)

