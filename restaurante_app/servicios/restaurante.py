# Clase de servicio

class Restaurante:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_menu(self):
        print("MENÚ DEL RESTAURANTE")
        
        for producto in self.productos:
            print(producto.mostrar_informacion())
            