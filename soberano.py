import os
import json

def guardar_en_soberano(entorno):
    ruta = "entorno_soberano/registro.json"
    if not os.path.exists("entorno_soberano"):
        os.makedirs("entorno_soberano")

    try:
        with open(ruta, "r") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        datos = []

    if entorno not in datos:
        datos.append(entorno)
        with open(ruta, "w") as archivo:
            json.dump(datos, archivo, indent=4)
        print("🜃 Entorno soberano registrado.")
    else:
        print("🜃 Entorno ya estaba consagrado. No se repite.")
