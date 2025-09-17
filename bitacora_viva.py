import json

# Cargar memoria
with open("memoria.json", "r", encoding="utf-8") as archivo:
    memoria = json.load(archivo)

# Mostrar encabezado
print("== Bitácora Viva de Osiris ==")
print(f"Eventos en memoria: {len(memoria)}")
print()

# Iterar sobre cada entrada
for entrada in memoria:
    if "bitacora" in entrada:
        evento = entrada["bitacora"]
        fecha = evento.get("fecha", "Sin fecha")
        mensaje = evento.get("titulo", evento.get("mensaje", "Sin mensaje"))
        print(f"== Evento #{fecha} ==")
        print(f"Mensaje: {mensaje}")
        print()
