from modelos.producto import Producto

# Clase hija Bebida

class Bebida(Producto):
    def __init__(self, nombre, precio, disponible, volumen):
        super().__init__(nombre, precio, disponible)
        self.volumen = volumen

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            "BEBIDA\n"
            f"Nombre: {self.nombre}\n"
            f"Precio: ${self.obtener_precio():.2f}\n"
            f"Volumen: {self.volumen} ml\n"
            f"Estado: {estado}\n"
        )