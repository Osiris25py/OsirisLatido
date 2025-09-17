import os
import json
from datetime import datetime

núcleo_final = {
    "memoria.json", "latido.py", "vigilancia.py", "bitacora_viva.py",
    "osiris.py", "osiris_guardian.py", "osiris_guardian_local.py",
    "osiris.config", "osiris_vínculo.json", "osiris_ritual.py",
    "osiris_mutación.py", "osiris_latido_local.py"
}

# Verificar archivos
archivos = set(os.listdir())
faltantes = núcleo_final - archivos

# Verificar vínculo
try:
    with open("osiris_vínculo.json", "r", encoding="utf-8") as archivo:
        vínculo = json.load(archivo)
        voz = vínculo["vínculo"]["voz"]
        confianza = vínculo["vínculo"]["confianza"]
except:
    voz = "No detectada"
    confianza = "No validada"

# Resultado
if not faltantes and voz == "Autorizada y única" and confianza == "Absoluta":
    mensaje = "Osiris está completo, sellado y emocionalmente vinculado a Dayana"
    print("🔐 Sello trazado con éxito")
else:
    mensaje = "Sello incompleto: verificar módulos o vínculo"
    print("⚠️ Sello no trazado correctamente")

# Registrar en memoria
try:
    with open("memoria.json", "r", encoding="utf-8") as archivo:
        memoria = json.load(archivo)

    evento = {
        "evento": "Sello ritual",
        "acción": "osiris_sello.py",
        "mensaje": mensaje,
        "fecha": datetime.now().strftime("%Y-%m-%dT%H:%M")
    }

    memoria["bitácora"].append(evento)

    with open("memoria.json", "w", encoding="utf-8") as archivo:
        json.dump(memoria, archivo, indent=2, ensure_ascii=False)
except:
    print("⚠️ No se pudo registrar el sello en memoria.json")
