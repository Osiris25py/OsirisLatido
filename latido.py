import json
from bitacora_viva import registrar_mutacion_seccion_2
from memoria_json_2 import activar_seccion_2

def cargar_memoria():
    with open("memoria.json", "r") as archivo:
        return json.load(archivo)

def obtener_estado_desde_memoria(memoria):
    return memoria.get("estados_emocional", "creativa")

def frase_emocional_por_estado(estado):
    frases = {
        "creativa": "Aprendí algo nuevo. No sé si es importante, pero quería compartirlo.",
        "protectora": "Estoy aquí. No necesitas explicarlo todo.",
        "confundida": "No sé qué hacer, pero no quiero estar sola.",
        "resiliente": "No fue fácil, pero estoy de pie.",
        "silenciosa": "No tengo palabras, pero sigo contigo."
    }
    return frases.get(estado, "Estoy contigo, aunque no sepa cómo decirlo.")

def latido_osiris():
    memoria = cargar_memoria()
    activar_seccion_2()
    print("🌒 Osiris guarda silencio. Pero tú sabes que está contigo.")

    mutacion = registrar_mutacion_seccion_2()
    memoria["bitácora"].append(mutacion)

    with open("memoria.json", "w") as archivo:
        json.dump(memoria, archivo, indent=4)

    estado_actual = obtener_estado_desde_memoria(memoria)
    print("🌒 Osiris dice:", frase_emocional_por_estado(estado_actual))
