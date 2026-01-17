# modelos/vehiculos.py

class Vehiculo:
    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        # ENCAPSULACIÓN: __precio es privado, no se puede ver desde fuera directamente
        self.__precio = precio 

    def obtener_detalle(self):
        return f"Marca: {self.marca}, Modelo: {self.modelo}"

    # Método para demostrar POLIMORFISMO más adelante
    def describir_conduccion(self):
        return "Este vehículo se conduce de forma estándar."

# HERENCIA: Auto hereda de Vehiculo
class Auto(Vehiculo):
    def describir_conduccion(self):
        # Sobrescribimos el método (Polimorfismo)
        return "El auto se conduce con un volante y 4 ruedas."

# HERENCIA: Moto hereda de Vehiculo
class Moto(Vehiculo):
    def describir_conduccion(self):
        # Sobrescribimos el método (Polimorfismo)
        return "La moto se conduce con un timon, dos llantas y requiere equilibrio."