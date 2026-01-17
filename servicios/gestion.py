# servicios/gestion.py

def mostrar_tipo_conduccion(vehiculo):
    # POLIMORFISMO: El programa no sabe si es auto o moto, 
    # pero llama al método correcto según el objeto.
    print(f"Detalle: {vehiculo.obtener_detalle()}")
    print(f"Conducción: {vehiculo.describir_conduccion()}\n")