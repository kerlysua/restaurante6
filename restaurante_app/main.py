from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

restaurante = Restaurante()

# Crear platillos
platillo1 = Platillo("Hamburguesa Especial", 8.50, True, 750)
platillo2 = Platillo("Pizza Familiar", 12.00, True, 1200)

# Crear bebidas
bebida1 = Bebida("Jugo Natural", 3.00, True, 500)
bebida2 = Bebida("Gaseosa", 1.75, False, 355)

# Agregar productos al restaurante
restaurante.agregar_producto(platillo1)
restaurante.agregar_producto(platillo2)
restaurante.agregar_producto(bebida1)
restaurante.agregar_producto(bebida2)

#Demostracion de encapsulacion
platillo1.cambiar_precio(9.50)

restaurante.mostrar_menu()  

