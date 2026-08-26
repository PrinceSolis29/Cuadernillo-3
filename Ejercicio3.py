#Ejercicio 3: Ticket con lista de comentarios (agregación uno a muchos)
class Ticket:
    def __init__(self, ticket_id, descripcion):
        self.ticket_id = ticket_id
        self.descripcion = descripcion
        # --- REQUISITO: Atributo inicia vacío ---
        self.comentarios = []

    # --- REQUISITO: Método para agregar a la lista ---
    def agregar_comentario(self, comentario):
        self.comentarios.append(comentario)
if __name__ == "__main__":
    # Creamos un ticket de prueba
    ticket_prueba = Ticket(101, "Falla de internet en el laboratorio")
    
    # Simulamos objetos de comentario (pueden ser textos simples para esta prueba rápida)
    comentario_1 = "Se reinició el router."
    comentario_2 = "El problema persiste, se revisará el cableado."
    comentario_3 = "El router funciona correctamente"
    
    # Agregamos los dos comentarios
    ticket_prueba.agregar_comentario(comentario_1)
    ticket_prueba.agregar_comentario(comentario_2)
    #ticket_prueba.agregar_comentario(comentario_3)
    
    print(f"Cantidad de comentarios en el ticket == {len(ticket_prueba.comentarios)}")
    
    