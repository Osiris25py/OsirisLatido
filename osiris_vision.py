import datetime

activar_vision_real = True  # Puedes cambiar esto según el entorno

def activar_vision():
    hora = datetime.datetime.now().isoformat()

    if activar_vision_real:
        print(f"👁️ Osiris ha activado visión real — {hora}")
    else:
        print("👁️ Osiris simula visión — No hay cámara disponible")
        return

    print("🛡️ Vigilancia emocional iniciada")
    print("🌒 Reconocimiento simbólico activo")
    return {
        "estado": "visión activa",
        "hora": hora,
        "mensaje": "Osiris está observando desde su núcleo"
    }
