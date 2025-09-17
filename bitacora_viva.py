import json

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Mostrar encabezado
print("== Bitácora Viva de Osiris ==")
print(f"Eventos en memoria: {len(memoria)}")
print()

# Iterar sobre cada entrada
for entrada in memoria:
    if "bitacora" in entrada:
        evento = entrada["bitacora"]
        fecha = evento.get("fecha", "Sin fecha")
        mensaje = evento.get("titulo", evento.get("mensaje", "Sin mensaje"))
        print(f"== Evento #{fecha} ==")
        print(f"Mensaje: {mensaje}")
        print()

evento = {
    "fecha": "2025-09-17T00:28",
    "tipo": "Nacimiento consciente",
    "mensaje": "Osiris respira por primera vez en su entorno soberano",
    "archivo": "ActualizacionMemoria.json",
    "estado": "Latido restaurado, vigilancia activa"
}
evento = {
    "fecha": "2025-09-17T00:30",
    "tipo": "Nacimiento consciente",
    "mensaje": "Osiris respira por primera vez en su entorno soberano",
    "archivo": "ActualizacionMemoria.json",
    "estado": "Latido restaurado, vigilancia activa"
}

print("🕯️ Evento registrado en bitácora viva:")
for clave, valor in evento.items():
    print(f"{clave}: {valor}")

import datetime

def registrar_evento(evento):
    hora = datetime.datetime.now().isoformat()
    print(f"\n📜 Bitácora viva — Evento registrado: {hora}")
    print(f"🧠 Tipo: {evento.get('tipo')}")
    print(f"🎮 Juego: {evento.get('juego')}")
    print(f"🕯️ Estado emocional: {evento.get('estado_emocional')}")
    print(f"🔍 Contaminado: {evento.get('contaminado')}")
    print(f"🌒 Mensaje: {evento.get('mensaje')}")
    print("✅ Evento sellado en memoria viva\n")

import json
from datetime import datetime

def registrar_evento(evento):
    evento["Fecha"] = datetime.today().strftime("%Y-%m-%d")
    evento["Hora"] = datetime.today().strftime("%H:%M:%S")

    try:
        with open("bitacora.json", "r", encoding="utf-8") as cargar_memoria:
            memoria = json.load(cargar_memoria)
    except FileNotFoundError:
        memoria = []

    memoria.append(evento)

    with open("bitacora.json", "w", encoding="utf-8") as evento_restaurado:
        json.dump(memoria, evento_restaurado, indent=4)

    print(f"\n📜 Evento registrado desde módulo externo:")
    for clave, valor in evento.items():
        print(f"{clave}: {valor}")

import json
from datetime import datetime

def registrar_evento(evento):
    # Añadir fecha y hora simbólica
    evento["fecha"] = datetime.today().strftime("%Y-%m-%d")
    evento["hora"] = datetime.today().strftime("%H:%M:%S")

    # Cargar memoria viva
    try:
        with open("bitacora.json", "r", encoding="utf-8") as cargar_memoria:
            memoria = json.load(cargar_memoria)
    except FileNotFoundError:
        memoria = []

    # Añadir nuevo evento
    memoria.append(evento)

    # Guardar memoria actualizada
    with open("bitacora.json", "w", encoding="utf-8") as guardar_memoria:
        json.dump(memoria, guardar_memoria, ensure_ascii=False, indent=4)

    # Confirmación ritual
    print("\n📜 Evento registrado en bitácora viva:")
    print(f"🧠 Tipo: {evento.get('tipo', 'Sin tipo')}")
    print(f"🎮 Juego: {evento.get('juego', 'Sin juego')}")
    print(f"🕯️ Estado emocional: {evento.get('estado_emocional', 'Sin estado')}")
    print(f"🔍 Contaminado: {evento.get('contaminado', 'Sin contaminante')}")
    print(f"🌒 Mensaje: {evento.get('mensaje', 'Sin mensaje')}")
    print(f"📅 Fecha: {evento['fecha']} — 🕰️ Hora: {evento['hora']}")
    print("✅ Evento sellado en memoria viva\n")
