import os
import json
from datetime import datetime

# Archivos esenciales
archivos_clave = [
    "memoria.json",
    "latido.py",
    "vigilancia.py",
    "bitacora_viva.py",
    "osiris.py"
]

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Verificación
alertas = []
for archivo in archivos_clave:
    if not os.path.exists(archivo):
        alertas.append(f"❌ Archivo ausente: {archivo}")
    elif os.path.getsize(archivo) == 0:
        alertas.append(f"⚠️ Archivo vacío: {archivo}")

# Registrar en bitácora si hay alertas
if alertas:
    evento = {
        "evento": "Alerta de integridad",
        "acción": "Verificación por osiris_guardian.py",
        "mensaje": "Se detectaron anomalías en los módulos trazados",
        "fecha": datetime.now().strftime("%Y-%m-%dT%H:%M"),
        "detalles": alertas
    }
    memoria["bitácora"].append(evento)

    with open("memoria.json", "w", encoding="utf-8") as archivo:
        json.dump(memoria, archivo, indent=2, ensure_ascii=False)

    print("🚨 Alertas detectadas:")
    for alerta in alertas:
        print(alerta)
else:
    print("🛡️ Integridad confirmada: Todos los módulos están presentes y activos.")
