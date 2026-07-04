Sistema De Restaurante - Programación Orientada a Objetos (POO)
Nombre del Estudiante
Kerly Alexandra Suárez Malavé
Descripción deL proyecto
Este proyecto consiste en el dersarrollo de un sistema para administrar los productos
de un restaurante utilizando los principios de la Programación Orientada a Objetos (POO) en Python.
El sistema permite registrar platillos y bebidas, almacenarlos en una lista y mostrar  su información 
de forma organizada mediante una clase de servicios.

Estructura del proyecto
restaurante_ap modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py

README.md

Descripción de los archivos
producto.py: Contiene la clase padre Producto, donde se definen los atributos comunes de todos los productos del restaurante.
platillo.py: Contiene la clase Platillo, que hereda de Producto y agrega el atributo calorias.
bebida.py: Contiene la clase Bebida, que hereda de Producto y agrega el atributo volumen.
restaurante.py: Contiene la clase Restaurante, encargada de almacenar los productos en una lista y mostrar el menú.
main.py: Archivo principal desde el cual se crean los objetos y se ejecuta el programa.

Relación de herencia

La clase Producto es la clase padre del sistema. De ella heredan las clases Platillo y Bebida, las cuales reutilizan los atributos comunes mediante super() y añaden características propias.

Producto
├── Platillo
└── Bebida
Atributo encapsulado

Se aplicó encapsulación al atributo __precio de la clase Producto. Este atributo es privado y únicamente puede consultarse o modificarse mediante los métodos:

obtener_precio()
cambiar_precio()

Además, el método cambiar_precio() valida que el nuevo precio sea mayor que cero.

Polimorfismo

El polimorfismo se demuestra mediante el método mostrar_informacion(), el cual es sobrescrito en las clases Platillo y Bebida.

Cuando la clase Restaurante recorre la lista de productos y ejecuta este método, cada objeto muestra su información según su tipo, sin importar si es un platillo o una bebida.

Reflexión

La Programación Orientada a Objetos permite desarrollar aplicaciones más organizadas, reutilizables y fáciles de mantener. La utilización de herencia, encapsulación y polimorfismo facilita la creación de sistemas modulares, reduce la duplicación de código y mejora la escalabilidad del software. Este proyecto permitió comprender la importancia de estructurar adecuadamente un programa utilizando buenas prácticas de desarrollo en Python.
