class Producto:
    def __int__(self, nombre, precio, disponible):
          self.nombre = nombre    # str
          self.precio = precio    # float
          self.disponible = disponible #bool

    def __str__(self):
        return f"Producto: {self.nombre} - Precio: ${self.precio:.2f} - Disponible: {self.disponible}"