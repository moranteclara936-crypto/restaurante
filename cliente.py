class Cliente:
    def __init__(self, nombre, edad,
socio):
        self.nombre = nombre
        self.edad = edad
        self.socio = socio 
    def __str__(self):
            return f"Cliente: {self.nombre}- Edad: {self.edad} - Socio:{self.socio}"