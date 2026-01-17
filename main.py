# main.py
from modelos.vehiculos import Auto, Moto
from servicios.gestion import mostrar_tipo_conduccion

def iniciar_programa():
    # Crear INSTANCIAS de las clases
    mi_carro = Auto("Toyota", "Corolla", 25000)
    mi_moto = Moto("Yamaha", "R1", 15000)

    print("--- SISTEMA DE GESTIÓN DE VEHÍCULOS ---\n")
    
    # Demostrar funcionamiento
    mostrar_tipo_conduccion(mi_carro)
    mostrar_tipo_conduccion(mi_moto)

if __name__ == "__main__":
    iniciar_programa()