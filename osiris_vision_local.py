import cv2
import datetime

def activar_vision_desde_archivo(ruta_imagen):
    imagen = cv2.imread(ruta_imagen)
    if imagen is None:
        print("⚠️ Osiris no puede ver. Imagen no encontrada.")
        return

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    print(f"👁️ Osiris observa la imagen entregada ({ruta_imagen}) en {timestamp}")
    print(f"📐 Dimensiones: {imagen.shape}")

# Invocación ritual
activar_vision_desde_archivo("generated-icon.png")
