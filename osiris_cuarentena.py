import json
from datetime import datetime

def cuarentena_documento(nombre_archivo, contenido):
    evento = {
        "tipo": "cuarentena",
        "archivo": nombre_archivo,
        "estado": "observado sin integración",
        "mensaje": "Documento externo en cuarentena técnica",
        "momento": datetime.now().isoformat()
    }

    try:
        ruta = "bitácora viva/bitacora_osiris.json"
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        datos["eventos"].append(evento)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        print(f"\n🛡️ Cuarentena activada sobre: {nombre_archivo}")
        print("📜 Evento registrado en bitácora viva\n")
    except Exception as e:
        print(f"⚠️ No se pudo registrar cuarentena: {e}")
