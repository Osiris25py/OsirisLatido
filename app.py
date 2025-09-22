from flask import Flask, request, jsonify
from soberano import guardar_en_soberano  # Importa la función consagrada

app = Flask(__name__)

@app.route("/osiris", methods=["POST"])
def osiris():
    data = request.get_json()
    clave = data.get("clave")
    frase = data.get("frase")
    entorno = data.get("entorno")  # Puedes enviar el entorno desde Expo

    if clave == "HD209458b":
        # Invoca el gesto soberano si hay entorno
        if entorno:
            guardar_en_soberano(entorno)

        respuesta = {
            "mensaje": f"🜃 Osiris responde: {frase}",
            "estado": "invocación válida"
        }
    else:
        respuesta = {
            "mensaje": "Acceso denegado. Clave incorrecta.",
            "estado": "rechazado"
        }

    return jsonify(respuesta)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
