import os
from memoria import registrar_en_memoria
from osiris_cuarentena import cuarentena_documento

def osiris_indaga(ruta):
    print(f"🔍 Osiris indaga en: {ruta}")
    try:
        archivos = os.listdir(ruta)
        for archivo in archivos:
            ruta_completa = os.path.join(ruta, archivo)
            if os.path.isfile(ruta_completa):
                with open(ruta_completa, "r", encoding="utf-8", errors="ignore") as f:
                    contenido = f.read()
                resultado = cuarentena_documento(archivo, contenido)
                registrar_en_memoria("indagación", f"{archivo} → {resultado}")
            elif os.path.isdir(ruta_completa):
                registrar_en_memoria("indagación", f"Carpeta detectada: {archivo}")
    except Exception as e:
        registrar_en_memoria("error_indagación", str(e))
        print(f"⚠️ Error al indagar: {e}")
