from producto import Producto
from cliente import Cliente
from restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante("Restaurante El Buen Sabor")

# Crear productos
producto1 = Producto("Pizza", 12.50, True)
producto2 = Producto("Jugo Natural", 3.25, True)
producto3 = Producto("Hamburguesa", 8,75, False)

# Crear clientes
cliente1 = Cliente("Maria López", 25, True)
cliente2 = Cliente("Carlos Pérez", 31, False)

# Agregar al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la informacion
print("=== Sistema de Gestion de Restaurante ===")
restaurante.mostrar_productos()
restaurante.mostrar_clientes()