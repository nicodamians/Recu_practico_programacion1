

def cargar_cantidad_vehiculos(cantidad):

    cantidad = int(input("Ingrese la cantidad de vehiculos que desea cargar: "))

    matriz_vehiculos = []

    for i in range (cantidad):

        fila = [0] * 5
        matriz_vehiculos += [fila]

    return matriz_vehiculos




def cargar_datos_vehiculos(lista_matriz_vehiculos):

    for i in range (len(lista_matriz_vehiculos)):

        patente = input("Ingrese la patente del vehiculo: ")
        marca = input("Ingrese la marca: ")
        modelo = input("Ingrese el modelo: ")
        anio = int(input("Ingrese año del vehiculo: "))
        cantidad_horas_estacionado = int(input("Ingrese la cantidad de horas de estacionamiento: "))


        lista_matriz_vehiculos[i][0] = patente
        lista_matriz_vehiculos[i][1] = marca
        lista_matriz_vehiculos[i][2] = modelo
        lista_matriz_vehiculos[i][3] = anio
        lista_matriz_vehiculos[i][4] = cantidad_horas_estacionado

    return lista_matriz_vehiculos


def mostrar_total_vehiculos(vehiculos):

    return f"Listado total de vehiculos: {vehiculos}"


def ordenar_vehiculos_por_anio(vehiculos):

    n = len(vehiculos)

    for i in range (n-1):
        for j in range (n-1-i):
            if vehiculos[j][3] < vehiculos[j+1][3]:
                aux = vehiculos[j+1][3]
                vehiculos[j+1][3] = vehiculos[j][3]
                vehiculos[j+1][3] = aux
    return vehiculos


def mostrar_vehiculos_mas_cuatro_horas(vehiculos):

    vehiculos_mas_cuatro_horas_estacionados = []

    for i in range (len(vehiculos)):
        if vehiculos[i][4] > 4:
            vehiculos_mas_cuatro_horas_estacionados += vehiculos[i]
        else:
            vehiculos_mas_cuatro_horas_estacionados = "No hay vehiculos con mas de 4 hs estacionados actualmente." 

    return f"Vehiculos con mas de 4 hs estacionados: {vehiculos_mas_cuatro_horas_estacionados}"



def promediar_horas_estacionadas(vehiculos):

    cantidad_de_vehiculos = len(vehiculos)
    total_horas_estacionadas = 0

    for i in range (cantidad_de_vehiculos):
        total_horas_estacionadas += vehiculos[i][4]

    promedio_horas_estacionadas = total_horas_estacionadas / cantidad_de_vehiculos

    return f"El promedio de hs estacionadas es de: {promedio_horas_estacionadas}"


def mostrar_vehiculos_marca_ford(vehiculos):

    vehiculos_marca_ford = []

    for i in range (len(vehiculos)):
        if vehiculos[i][1] == "ford":
            vehiculos_marca_ford += vehiculos[i]

    if vehiculos_marca_ford == []:
        return f"No hay vehiculos de esa marca actualmente."
    else:
        return f"Vehiculos marca Ford: {vehiculos_marca_ford}"            