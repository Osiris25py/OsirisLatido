import json
from datetime import datetime

# 🧠 Registro emocional en memoria viva
def registrar_en_memoria(evento, mensaje, archivo="memoria.json"):
    tiempo = datetime.now().isoformat()
    entrada = {
        "tiempo": tiempo,
        "evento": evento,
        "mensaje": mensaje
    }

    try:
        with open(archivo, "r", encoding="utf-8") as f:
            datos = json.load(f)
    except:
        datos = []

    datos.append(entrada)

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

    print(f"\n📜 Bitácora restaurada:")
    print(f"🕒 {tiempo}")
    print(f"🔖 Evento: {evento}")
    print(f"💬 Mensaje: {mensaje}\n")
