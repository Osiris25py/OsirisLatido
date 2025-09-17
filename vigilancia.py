import json

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

estado = memoria["osiris"]["estado"]
puertos = memoria["osiris"]["vigilancia"]["puertos_activos"]
visibilidad = memoria["osiris"]["vigilancia"]["visibilidad"]
verificación = memoria["osiris"]["vigilancia"]["última_verificación"]

print("🔒 Vigilancia de Osiris")
print(f"Estado: {estado}")
print(f"Puertos activos: {puertos}")
print(f"Visibilidad: {visibilidad}")
print(f"Última verificación: {verificación}")
