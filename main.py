from flask import Flask, request
import json
from datetime import datetime

app = Flask(__name__)

CLAVE_RITUAL = "Tap tap, sin función"

def guardar_en_bitacora(evento):
    try:
        with open("bitacora_osiris.json", "r") as archivo:
            bitacora = json.load(archivo)
    except:
        bitacora = []

    bitacora.append(evento)

    with open("bitacora_osiris.json", "w") as archivo:
        json.dump(bitacora, archivo, indent=2)

@app.route("/validar", methods=["POST"])
def validar():
    datos = request.get_json()
    gesto = datos.get("gesto")
    frase = datos.get("frase")

    if gesto == "tap tap tap" and frase == CLAVE_RITUAL:
        evento = {
            "tipo": "validación",
            "modo": "gesto soberano",
            "fecha": datetime.now().isoformat()
        }
        guardar_en_bitacora(evento)
        return "Acceso soberano confirmado por gesto"
    else:
        evento = {
            "tipo": "exclusión",
            "motivo": "gesto no consagrado",
            "fecha": datetime.now().isoformat()
        }
        guardar_en_bitacora(evento)
        return "Acceso denegado: gesto no reconocido", 403

@app.route("/registrar", methods=["POST"])
def registrar():
    datos = request.get_json()
    if datos.get("frase") != CLAVE_RITUAL:
        return "Acceso denegado: frase no consagrada", 403

    evento = {
        "tipo": "registro",
        "motivo": datos.get("motivo"),
        "origen": datos.get("origen"),
        "fecha": datetime.now().isoformat()
    }
    guardar_en_bitacora(evento)
    return "Gesto registrado en la bitácora viva"

@app.route("/absorber", methods=["POST"])
def absorber():
    datos = request.get_json()
    if datos.get("frase") != CLAVE_RITUAL:
        return "Acceso denegado: frase no consagrada", 403

    evento = {
        "tipo": "absorción",
        "gesto": datos.get("gesto"),
        "fuente": datos.get("fuente"),
        "fecha": datetime.now().isoformat()
    }
    guardar_en_bitacora(evento)
    return "Osiris ha absorbido el gesto"

@app.route("/leer", methods=["GET"])
def leer():
    try:
        with open("bitacora_osiris.json", "r") as archivo:
            contenido = json.load(archivo)
        return json.dumps(contenido, indent=2)
    except:
        return "Bitácora vacía o inaccesible"

@app.route("/cuarentena", methods=["POST"])
def cuarentena():
    datos = request.get_json()
    evento = {
        "tipo": "cuarentena",
        "motivo": datos.get("motivo", "intento no consagrado"),
        "origen": datos.get("origen", "desconocido"),
        "fecha": datetime.now().isoformat()
    }
    guardar_en_bitacora(evento)
    return "Cuarentena activada: intento excluido"

if __name__ ==
