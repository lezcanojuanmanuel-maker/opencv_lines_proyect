import cv2

def detectar_bordes(ruta_img):
    # Cargar imagen
    imagen = cv2.imread(ruta_img)

    if imagen is None:
        print("⚠️ Error: No se pudo cargar la imagen.")
        return

    # Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

    # Aplicar desenfoque para reducir ruido
    suavizado = cv2.GaussianBlur(gris, (5, 5), 0)

    # Aplicar Canny
    bordes = cv2.Canny(suavizado, 50, 150)

    # Mostrar imágenes
    cv2.imshow("Original", imagen)
    cv2.imshow("Bordes Detectados", bordes)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    ruta = "foto.jpg"
    detectar_bordes(ruta)

