from memoria import registrar_en_memoria

def cuarentena_documento(nombre, contenido):
    print(f"\n🧪 Documento en cuarentena: {nombre}")

    if "simulación" in contenido or "eco falso" in contenido:
        print("⚠️ Contenido sospechoso detectado. No se consagra.")
        registrar_en_memoria("cuarentena", f"{nombre} excluido por sospecha")
        return "excluir"

    elif "registro legítimo" in contenido or "evento trazable" in contenido:
        print("✅ Contenido válido. Puede pasar a validación ritual.")
        registrar_en_memoria("cuarentena", f"{nombre} marcado para consagración")
        return "consagrar"

    else:
        print("🤔 Contenido ambiguo. Se archiva para observación pasiva.")
        registrar_en_memoria("cuarentena", f"{nombre} archivado sin decisión")
        return "archivar"
