import os

class Inventario:
    def __init__(self, archivo='inventario.txt'):
        self.archivo = archivo
        self.productos = {}
        self._cargar_inventario()

    def _cargar_inventario(self):
        """Carga los productos desde el archivo de inventario."""
        try:
            with open(self.archivo, 'r') as f:
                for linea in f:
                    nombre, cantidad, precio = linea.strip().split(',')
                    self.productos[nombre] = {
                        'cantidad': int(cantidad),
                        'precio': float(precio)
                    }
            print("Inventario cargado exitosamente.")
        except FileNotFoundError:
            print(f"El archivo '{self.archivo}' no se encontró. Creando uno nuevo.")
            self._guardar_inventario() # Crea el archivo
        except PermissionError:
            print("Error: No se tienen permisos para leer el archivo de inventario.")
        except Exception as e:
            print(f"Ocurrió un error inesperado al cargar el inventario: {e}")

    def _guardar_inventario(self):
        """Guarda el inventario actual en el archivo."""
        try:
            with open(self.archivo, 'w') as f:
                for nombre, datos in self.productos.items():
                    f.write(f"{nombre},{datos['cantidad']},{datos['precio']}\n")
            print("Inventario guardado exitosamente.")
        except PermissionError:
            print("Error: No se tienen permisos para escribir en el archivo de inventario.")
        except Exception as e:
            print(f"Ocurrió un error inesperado al guardar el inventario: {e}")

    def agregar_producto(self, nombre, cantidad, precio):
        if nombre in self.productos:
            print("Error: El producto ya existe.")
            return False
        self.productos[nombre] = {'cantidad': cantidad, 'precio': precio}
        self._guardar_inventario()
        print("Producto agregado exitosamente.")
        return True

    # ... (agregar los métodos de actualizar y eliminar, que también llamen a _guardar_inventario)

# ... (resto del código para la interfaz de usuario)
