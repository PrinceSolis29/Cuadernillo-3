#Ejercicio 5: Clase usuario consolidad con describir()
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def describir(self):
        # Unimos las cadenas con el formato que pide el cuadernillo
        return f"{self.nombre} ({self.correo})"
if __name__ == "__main__":
    # Probando el caso del cuadernillo
    usuario1 = Usuario("Ana Lopez", "ana@umg.edu.gt")
    print("Salida obtenida:", usuario1.describir())
