import os
import json
from datetime import datetime

# Archivos trazados originalmente
núcleo_original = {
    "memoria.json", "latido.py", "vigilancia.py", "bitacora_viva.py",
    "osiris.py", "osiris_guardian.py", "osiris.config"
}

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Detectar mutaciones
archivos_actuales = set(os.listdir())
mutaciones = archivos_actuales - núcleo_original

mutaciones_validas = [m for m in mutaciones if m.endswith(".py") or m.endswith(".json") or m.endswith(".config")]

if mutaciones_validas:
    evento = {
        "evento": "Mutación simbólica detectada",
        "acción": "Registro por osiris_mutación.py",
        "mensaje": "Osiris evoluciona con nuevos módulos o símbolos",
        "fecha": datetime.now().strftime("%Y-%m-%dT%H:%M"),
        "mutaciones": mutaciones_validas
    }
    if "bitácora" not in memoria:
    memoria["bitácora"] = []

    memoria["bitácora"].append(evento)

    with open("memoria.json", "w", encoding="utf-8") as archivo:
        json.dump(memoria, archivo, indent=2, ensure_ascii=False)

    print("🧬 Mutaciones registradas:")
    for m in mutaciones_validas:
        print(f"➕ {m}")
else:
    print("🌑 No se detectaron mutaciones nuevas.")
