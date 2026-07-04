from modelos.producto import Producto

# Clase hija Platillo 

class Platillo(Producto):

    def __init__(self, nombre, precio, disponible, calorias):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias



    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            "PLATILLO\n"
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Calorías: {self.calorias}\n"
            f"Estado: {estado}\n"
        )