import json
from datetime import datetime

def registrar_exclusion(origen, motivo):
    evento = {
        "tipo": "exclusión",
        "origen": origen,
        "motivo": motivo,
        "momento": datetime.now().isoformat(),
        "estado": "excluido y blindado"
    }

    try:
        ruta = "bitácora viva/bitacora_osiris.json"
        with open(ruta, "r", encoding="utf-8") as f:
            datos = json.load(f)
        datos["eventos"].append(evento)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)
        print(f"\n🛡️ Exclusión registrada: {origen}")
        print("📜 Evento sellado en bitácora viva\n")
    except Exception as e:
        print(f"⚠️ No se pudo registrar la exclusión: {e}")
