#Ejercicio 10: Clase GestorUsuarios
class GestorUsuarios:
    def __init__(self):
        # Lista de almacenamiento de los usuarios
        self._usuarios = []

    def registrar_usuario(self, usuario):
        self._usuarios.append(usuario)

    def buscar_por_correo(self, correo):
        # Recorremos la lista para buscar el correo idéntico
        for u in self._usuarios:
            if u.correo == correo:
                return u
        # Si termina el ciclo y no lo encuentra, por defecto devuelve None
        return None
    
if __name__ == "__main__":
    #correr correo
    class UsuarioDummy:
        def __init__(self, nombre, correo):
            self.nombre = nombre
            self.correo = correo

    # Instanciamos el gestor y registramos un usuario
    gestor = GestorUsuarios()
    u1 = UsuarioDummy("Carlos Gomez", "carlos@umg.edu.gt")
    gestor.registrar_usuario(u1)
    
    # CASO 1: Buscar correo que SÍ está registrado
    busqueda1 = gestor.buscar_por_correo("carlos@umg.edu.gt")
    if busqueda1:
        print(f"Encontrado con éxito: {busqueda1.nombre}")
    else:
        print("Error: No se encontró al usuario.")

    # CASO 2: Buscar correo que NO está registrado
    busqueda2 = gestor.buscar_por_correo("xxxxxxxx@umg.edu.gt")
    print(f"Resultado (None): {busqueda2}")

