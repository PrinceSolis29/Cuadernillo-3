#Ejercicio 13: Integrar comentarios al menú
#agregar las clases anteriores
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def describir(self):
        return f"{self.nombre} ({self.correo})"


class Comentario:
    def __init__(self, autor, texto):
        if not texto or texto.strip() == "":
            raise ValueError("El texto del comentario no puede estar vacío")
        self._autor = autor
        self._texto = texto.strip()

    def __str__(self):
        return f"{self._autor.nombre}: {self._texto}"


class Ticket:
    def __init__(self, ticket_id, descripcion):
        self.ticket_id = ticket_id
        self.descripcion = descripcion
        self.comentarios = []

    def agregar_comentario(self, comentario):
        self.comentarios.append(comentario)


class GestorTickets:
    def __init__(self):
        self._tickets = []

    def registrar_ticket(self, t):
        self._tickets.append(t)


def opcion_agregar_comentario(gestor_tickets, usuario_actual):
    print("\n--- AGREGAR COMENTARIO A TICKET ---")
    
    try:
        id_buscar = int(input("Ingrese el ID del ticket: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    # Buscamos el ticket en el gestor (asumiendo que tu gestor tiene buscar_ticket)
    # Si en tu código el método se llama diferente, cámbialo aquí
    ticket_encontrado = None
    for t in gestor_tickets._tickets:
        if t.ticket_id == id_buscar:
            ticket_encontrado = t
            break

    if not ticket_encontrado:
        print("Error: No se encontró ningún ticket con ese ID.")
        return

    texto_comentario = input("Escriba su comentario: ")

    try:
        # Intentamos crear el comentario (aquí salta el error si va vacío)
        # Usamos la clase Comentario que programamos en el Ejercicio 1
        nuevo_comentario = Comentario(usuario_actual, texto_comentario)
        
        # Lo metemos al ticket usando el método del Ejercicio 3
        ticket_encontrado.agregar_comentario(nuevo_comentario)
        print("¡Éxito! El comentario fue guardado en el ticket.")
        
    except ValueError as e:
        # Capturamos la validación del Ejercicio 1 si mandan espacios en blanco
        print(f"Error: {e}")
        
if __name__ == "__main__":
    # Creamos un entorno mínimo para la prueba usando tus clases reales
    usuario_ana = Usuario("Ana Lopez", "ana@umg.edu.gt")
    ticket_valido = Ticket(505, "Problema con la base de datos")
    
    gestor = GestorTickets()
    gestor.registrar_ticket(ticket_valido)
    
    print("CASO 1 (ID EXISTENTE) ---")
    opcion_agregar_comentario(gestor, usuario_ana)
    
    # --- PRUEBA CASO 2: Probar con cualquier número (ej. 999) para ver el error ---
    print("\nCASO 2 (ID INEXISTENTE) ---")
    opcion_agregar_comentario(gestor, usuario_ana)
