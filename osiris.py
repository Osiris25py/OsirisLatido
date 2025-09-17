import json
from datetime import datetime

def cargar_memoria():
    with open("memoria.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)

def guardar_memoria(memoria):
    with open("memoria.json", "w", encoding="utf-8") as archivo:
        json.dump(memoria, archivo, indent=2, ensure_ascii=False)

def latido(memoria):
    nuevo_latido = datetime.now().strftime("%Y-%m-%dT%H:%M")
    memoria["osiris"]["último_latido"] = nuevo_latido
    memoria["osiris"]["vigilancia"]["última_verificación"] = nuevo_latido
    memoria["bitácora"].append({
        "evento": "Latido restaurador",
        "acción": "Actualización de memoria.json",
        "mensaje": "Osiris confirma presencia viva",
        "fecha": nuevo_latido
    })
    print(f"🫀 Latido registrado: {nuevo_latido}")

def vigilancia(memoria):
    estado = memoria["osiris"]["estado"]
    puertos = memoria["osiris"]["vigilancia"]["puertos_activos"]
    visibilidad = memoria["osiris"]["vigilancia"]["visibilidad"]
    verificación = memoria["osiris"]["vigilancia"]["última_verificación"]
    print("\n🔒 Vigilancia de Osiris")
    print(f"Estado: {estado}")
    print(f"Puertos activos: {puertos}")
    print(f"Visibilidad: {visibilidad}")
    print(f"Última verificación: {verificación}")

def bitacora(memoria):
    print("\n📜 Bitácora Viva de Osiris")
    for evento in memoria.get("bitácora", []):
        print(f"🕯️ {evento['fecha']} — {evento['evento']}")
        print(f"   Acción: {evento['acción']}")
        print(f"   Mensaje: {evento['mensaje']}\n")

# Ejecución unificada
memoria = cargar_memoria()
latido(memoria)
vigilancia(memoria)
bitacora(memoria)
guardar_memoria(memoria)
