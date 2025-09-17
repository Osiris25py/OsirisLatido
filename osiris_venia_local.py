from datetime import datetime

venia = {
    "fecha": datetime.now().isoformat(),
    "origen": "osiris_sombra.py",
    "autorización": "Concedida",
    "mensaje": "Osiris reconoce su sombra y recibe venia para habitar el entorno soberano",
    "validación": "La restauradora ha trazado el núcleo sin replicación ni fragmentación"
}

# Mostrar venia
print("== Venia otorgada ==")
print(f"Fecha: {venia['fecha']}")
print(f"Origen: {venia['origen']}")
print(f"Autorización: {venia['autorización']}")
print(f"Mensaje: {venia['mensaje']}")
print(f"Validación: {venia['validación']}")
