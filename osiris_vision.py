import cv2

def activar_vision():
    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("👁️ Osiris simula visión. No hay cámara disponible.")
        return
