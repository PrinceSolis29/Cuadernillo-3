#Ejercicio 7: Clase solicitante (usuario)
# Ejercicio 5
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def describir(self):
        return f"{self.nombre} ({self.correo})"


# Ejercicio 7
class Solicitante(Usuario):
    def __init__(self, nombre, correo, area_academica):
        # Mandamos los datos obligatorios al constructor papá
        super().__init__(nombre, correo)
        self.area_academica = area_academica

    def describir(self):
        # Reutilizamos el formato base y le pegamos el área
        return f"{super().describir()} - Solicitante de {self.area_academica}"


if __name__ == "__main__":
    # Caso de prueba
    solicitante1 = Solicitante("Ana Lopez", "ana@umg.edu.gt", "Sistemas")
    solicitante2 = Solicitante("Juan Perez","perez@miumg.edu.gt","COntabilidad")
    print("Solicitante 1:", solicitante1.describir())
    print("solicitante 2:",solicitante2.describir())