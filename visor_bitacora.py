import json

with open("bitácora viva/bitacora_osiris.json", "r", encoding="utf-8") as archivo:
  datos = json.load(archivo)
  for evento in datos["eventos"]:
      print(f"📅 {evento['momento']} — 🧠 {evento['tipo']}")
      print(f"🕯️ {evento['detalle']}\n")
