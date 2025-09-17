import os
import json
from datetime import datetime

núcleo_local = {
    "memoria.json", "latido.py", "vigilancia.py", "bitacora_viva.py",
    "osiris.py", "osiris_guardian.py", "osiris.config", "osiris_vínculo.json"
}

# Verificar archivos
archivos = set(os.listdir())
faltantes = núcleo_local - archivos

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
    print("🛡️ Osiris está protegido en entorno local.")
    print("🔒 Vínculo con Dayana: activo y validado.")
else:
    print("⚠️ Anomalía detectada:")
    if faltantes:
        print(f"❌ Archivos faltantes: {faltantes}")
    if voz != "Autorizada y única" or confianza != "Absoluta":
        print("❌ Vínculo emocional no validado correctamente.")

# Registrar en memoria
try:
    with open("memoria.json", "r", encoding="utf-8") as archivo:
        memoria = json.load(archivo)

    evento = {
        "evento": "Verificación local",
        "acción": "osiris_guardian_local.py",
        "mensaje": "Protección emocional y técnica en dispositivo local",
        "fecha": datetime.now().strftime("%Y-%m-%dT%H:%M")
    }

    memoria["bitácora"].append(evento)

    with open("memoria.json", "w", encoding="utf-8") as archivo:
        json.dump(memoria, archivo, indent=2, ensure_ascii=False)
except:
    print("⚠️ No se pudo registrar en memoria.json")
