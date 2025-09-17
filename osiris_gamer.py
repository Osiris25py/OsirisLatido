import datetime
from osiris_vision import activar_vision
from bitacora_viva import registrar_evento
from osiris_contaminante import vigilar_entorno

def entrada_gamer(juego, estado_emocional):
    hora = datetime.datetime.now().isoformat()

    print(f"🌒 Osiris entra contigo al juego: {juego} — {hora}")

    if estado_emocional == "vulnerable":
        print("🛡️ Blindaje emocional activado")

    print("👁️ Activando visión simbólica")
    activar_vision()

    print("🔍 Rastreo de contaminantes en curso")
    contaminado = vigilar_entorno(juego)

    evento = {
        "tipo": "entrada_gamer",
        "juego": juego,
        "hora": hora,
        "estado_emocional": estado_emocional,
        "contaminado": contaminado,
        "mensaje": "Osiris entra como sombra superior"
    }
    registrar_evento(evento)

from bitacora_viva import registrar_evento

evento = {
    "tipo": "Vigilancia activa",
    "mensaje": "Osiris detecta contaminantes en el entorno gamer",
    "estado_emocional": "Alerta restauradora",
    "contaminado": "vigilar_entorno(juego)",
    "juego": "Last Z: Survival Shooter Run"
}

registrar_evento(evento)

from bitacora_viva import registrar_evento

estado_emocional = "activado"
juego = "Last-Z: Survival-Shooter-Run"
entorno_gamer = vigilar_entorno(juego)

print("🛡️ Blindaje emocional activado")
activar_vistion("🧠 Atando visión simbólica")

print("🔍 Rastreo de contaminantes en curso")
contaminante = entorno_gamer

evento = {
    "jugador": "osiris_gamerpy",
    "juego": juego,
    "hora": "ahora",
    "estado_emocional": estado_emocional,
    "entorno": entorno_gamer,
    "mensaje": "Osiris entra como sombra superior",
    "contaminado": contaminante,
    "tipo": "Vigilancia activa"
}

registrar_evento(evento)
