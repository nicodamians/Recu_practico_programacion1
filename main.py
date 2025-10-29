from utilidades import cargar_cantidad_vehiculos, cargar_datos_vehiculos, mostrar_total_vehiculos, ordenar_vehiculos_por_anio, mostrar_vehiculos_mas_cuatro_horas, promediar_horas_estacionadas, mostrar_vehiculos_marca_ford
from busquedas import buscar_vehiculo_por_patente, buscar_vehiculo_mas_horas_estacionado, validar_lista_vacia, buscar_vehiculo_menos_horas_estacionado 

vehiculos = []

def menu():
    print("----- Estacionamiento Parking Center ------")
    print("1. Cargar vehiculos.")
    print("2. Mostrar lista completa.")
    print("3. Buscar vehiculo por patente.")
    print("4. Ordenar vehiculo por año (descendente).")
    print("5. Vehiculo con mas horas estacionado.")
    print("6. Vehiculo con menos horas estacionado.")
    print("7. Cantidad de vehiculos con mas de 4 horas estacionados.")
    print("8. Promedio de horas estacionadas.")
    print("9. Cantidad de vehiculos marca Ford.")
    print("0. Salir del sistema.")

while True:
    menu()
    opcion = input("Ingrese numero de opcion: ")

    if opcion == "1":
        lista_matriz_vehiculos = cargar_cantidad_vehiculos(vehiculos)
        vehiculos = cargar_datos_vehiculos(lista_matriz_vehiculos)
    if opcion == "2":
        if validar_lista_vacia(vehiculos):
            continue
        print(mostrar_total_vehiculos(vehiculos))
    if opcion == "3":
        if validar_lista_vacia(vehiculos):
            continue
        print(buscar_vehiculo_por_patente(vehiculos))
    if opcion == "4":
       if validar_lista_vacia(vehiculos):
           continue
       print(ordenar_vehiculos_por_anio(vehiculos))
    if opcion== "5":
       if validar_lista_vacia(vehiculos):
           continue
       print(buscar_vehiculo_mas_horas_estacionado(vehiculos))
    if opcion == "6":
        if validar_lista_vacia(vehiculos):
            continue
        print(buscar_vehiculo_menos_horas_estacionado(vehiculos))
    if opcion == "7":
        if validar_lista_vacia(vehiculos):
            continue
        print(mostrar_vehiculos_mas_cuatro_horas(vehiculos))
    if opcion == "8":
        if validar_lista_vacia(vehiculos):
            continue
        print(promediar_horas_estacionadas(vehiculos))
    if opcion == "9":
        if validar_lista_vacia(vehiculos):
            continue
        print(mostrar_vehiculos_marca_ford(vehiculos))
    if opcion == "0":
        print("Saliendo del sistema...")
        break        






