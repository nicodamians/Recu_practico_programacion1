
def buscar_vehiculo_por_patente(vehiculos):

    patente_vehiculo_a_buscar = input("Ingrese la patente del vehiculo a buscar: ")

    vehiculo_encontrado = ""

    for i in range (len(vehiculos)):

        if vehiculos[i][0] == patente_vehiculo_a_buscar:
            
            return f"Vehiculo encontrado: patente {vehiculos[i][0]}, marca: {vehiculos[i][1]}, modelo: {vehiculos[i][2]}, año: {vehiculos[i][3]}, horas: {vehiculos[i][4]}"

    return f"No se encontro al vehiculo."


def buscar_vehiculo_mas_horas_estacionado(vehiculos):

    vehiculo_mas_horas = float("-inf")

    for i in range (len(vehiculos)):
        if vehiculos[i][4] > vehiculo_mas_horas:
            vehiculo_mas_horas = vehiculos[i][4]
            patente_vehiculo_mas_horas_estacionado = vehiculos[i][0]
            modelo_vehiculo_mas_horas_estacionado = vehiculos[i][2]
        return f"El vehiculo con mas horas estacionado es: {patente_vehiculo_mas_horas_estacionado}, modelo: {modelo_vehiculo_mas_horas_estacionado}"    



def buscar_vehiculo_menos_horas_estacionado(vehiculos):

    vehiculo_menos_horas = float("inf")

    for i in range (len(vehiculos)):
        if vehiculos[i][4] < vehiculo_menos_horas:
            vehiculo_menos_horas = vehiculos[i][4]
            patente_vehiculo_menos_horas_estacionado = vehiculos[i][0]
            modelo_vehiculo_menos_horas_estacionado = vehiculos[i][2]
        return f"El vehiculo con menos horas estacionado es: {patente_vehiculo_menos_horas_estacionado}, modelo: {modelo_vehiculo_menos_horas_estacionado}"


def validar_lista_vacia(vehiculos):

    if vehiculos == []:
        print("No hay vehiculos cargados en el sistema. Primero ingrese opcion Nro 1.")
        return True
    return False        