#Ejercicio 5: Clase usuario consolidad con describir()
class Usuario:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo

    def describir(self):
        # Unimos las cadenas con el formato que pide el cuadernillo
        return f"{self.nombre} ({self.correo})"
