import csv

with open(r"registro_peajes.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo, delimiter=";")

    for envio in lector:
        print(
            envio["vehiculo"],
            envio["peaje_1"],
            envio["peaje_2"],
            envio["peaje_3"],
            envio["estado"]
        )


def procesar_vehiculo():
    print("Procesar cada vehículo de la lista")
    

def recorrer_registros():
    print("Procesar cada vehículo de la lista")

def obtener_categoria():
    print("Procesar cada vehículo de la lista")

def consultar_vehiculo():
    print("Consultar Vehiculo")


# Menu de Opciones
while True:
    print("\n  ░░░░░░░░ SISTEMA DE REGISTRO DE PEAJES ░░░░░░░░ ")

    print("1 Ver Resumen")
    print("2 Consultar por Placa")
    print("3 Listar Vehiculos")
    print("4 Salir")
    

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":
        procesar_vehiculo()
    elif opcion == "2":
        recorrer_registros()
    elif opcion == "3":
        obtener_categoria()
    elif opcion == "4":
        print("Vuelva Pronto!")
        break
    else:
        print("Opción incorrecta. Intente nuevamente.")
