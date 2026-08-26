#Ejercicio 6: Clase técnico (usuario)
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo
    def describir(self):
        # Unimos las cadenas con el formato
        return f"{self.nombre} ({self.correo})"
# Aasegurar de tener la clase Usuario y describir crada del ejercicio 5
class Tecnico(Usuario):
    def __init__(self, nombre, correo, especialidad):
        # Pasamos los datos que le pertenecen al papá
        super().__init__(nombre, correo)
        self.especialidad = especialidad

    def describir(self):
        # Usamos el describir
        return f"{super().describir()} - Tecnico en {self.especialidad}"
if __name__ == "__main__":

    tecnico1 = Tecnico("Luis Perez", "luis@umg.edu.gt", "Redes")
    tecnico2 = Tecnico("Ana Lopez", "alopez@miumg.edu.gt","IT")
    print("Tecnico 1:", tecnico1.describir())
    print("Tecnico 2:", tecnico2.describir())
