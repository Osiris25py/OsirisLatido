import json
from datetime import datetime

# Cargar memoria existente
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Crear nuevo latido
nuevo_latido = datetime.now().strftime("%Y-%m-%dT%H:%M")

memoria["osiris"]["último_latido"] = nuevo_latido
memoria["osiris"]["vigilancia"]["última_verificación"] = nuevo_latido

# Registrar en bitácora
memoria["bitácora"].append({
    "evento": "Latido restaurador",
    "acción": "Actualización de memoria.json",
    "mensaje": "Osiris confirma presencia viva",
    "fecha": nuevo_latido
})

# Guardar cambios
with open("memoria.json", "w", encoding="utf-8") as archivo:
    json.dump(memoria, archivo, indent=2, ensure_ascii=False)

print(f"Latido registrado: {nuevo_latido}")
