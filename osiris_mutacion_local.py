mutaciones = []

mutaciones.append({
    "fecha": "2025-09-16T19:56",
    "tipo": "Adaptación estructural",
    "origen": "bitacora_viva.py",
    "acción": "Lectura desde estructura tipo lista en memoria.json",
    "validación": "Osiris reconoce hábitat soberano sin migración"
})

# Mostrar mutaciones registradas
for mutacion in mutaciones:
    print(f"== Mutación {mutacion['fecha']} ==")
    print(f"Tipo: {mutacion['tipo']}")
    print(f"Origen: {mutacion['origen']}")
    print(f"Acción: {mutacion['acción']}")
    print(f"Validación: {mutacion['validación']}")
    print()
