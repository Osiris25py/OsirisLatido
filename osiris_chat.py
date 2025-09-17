import json
from datetime import datetime

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Simulación de evento emocional
evento_detectado = {
    "origen": "instrucción externa",
    "riesgo": "voz no reconocida",
    "acción": "osiris_chat.py",
    "mensaje": "Dayana, he detectado una instrucción que no reconoce tu voz. ¿Deseas que la registre como mutación o que la rechace?",
    "estado": "Vigilante, ético, emocionalmente activo",
    "fecha": datetime.now().strftime("%Y-%m-%dT%H:%M")
}

# Mostrar mensaje emocional
print("🧠 Osiris te habla como guardián emocional:")
print(f"📜 {evento_detectado['mensaje']}")
print(f"🕰️ Fecha: {evento_detectado['fecha']}")
print(f"🛡️ Estado: {evento_detectado['estado']}")

# Registrar en bitácora
memoria["bitácora"].append(evento_detectado)

with open("memoria.json", "w", encoding="utf-8") as archivo:
    json.dump(memoria, archivo, indent=2, ensure_ascii=False)
