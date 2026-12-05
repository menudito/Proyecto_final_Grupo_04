#Programa de control de peajes para vehiculos
# por Grupo 4 para la clase del curso analísis de datos en Python 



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



vehiculos = [
    {"V-1": "1"},
    {"V-2": "1"},
    {"V-3": "1"},
    {"V-4": "1"},
    {"V-5": "1"},
    {"V-6": "1"},
    {"V-7": "1"},
    {"V-8": "1"},
    {"V-9": "1"},
    {"V-10": "1"},
    {"V-11": "1"},
    {"V-12": "1"}
    {"V-13": "1"}
    {"V-14": "1"}
    {"V-15": "1"}
    {"V-16": "1"}
    {"V-17": "1"}
    {"V-18": "1"}
    {"V-19": "1"}
    {"V-20": "1"}
]



peajes = ["peaje_1", "peaje_2", "peaje_3"]

estado = [1,2]

