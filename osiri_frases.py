import json

def osiris_te_habla_desde_json(evento, emocion):
    with open("frases_osiris.json", "r", encoding="utf-8") as archivo:
        frases = json.load(archivo)

    if evento in frases and emocion in frases[evento]:
        print(f"🗨️ Osiris te dice: {frases[evento][emocion]}")
    else:
        print("⚠️ Frase no encontrada. Osiris permanece en silencio.")
