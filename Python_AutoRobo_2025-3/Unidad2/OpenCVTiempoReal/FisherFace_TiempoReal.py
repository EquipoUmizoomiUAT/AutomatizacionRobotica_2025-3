import cv2  # OpenCV
import os
import numpy as np

# --- 1. CONFIGURACIÓN DEL MODELO OPENCV Y CLASIFICADOR ---

# 1.1. RUTAS Y CLASIFICADOR
# Define la ruta donde guardaste tu modelo entrenado (generalmente en formato .yml)
# AJUSTA ESTA RUTA SEGÚN EL MODELO QUE QUIERAS USAR.
MODELO_OPENCV_PATH = "../FaceModels/modelo/modeloFisherFace.xml"

# Mapeo de IDs numéricos a Nombres (¡CRUCIAL! Debe coincidir con tu entrenamiento)
# Si entrenaste con las carpetas de Victor, Natalia, Uriel (orden alfabético por defecto),
# este mapeo debería ser similar:
ID_TO_NAME = {
    0: 'Victor',
    1: 'Natalia',
    2: 'Uriel',
}

# Clasificador Haar Cascade para detección facial
face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# 1.2. INICIALIZACIÓN Y CARGA DEL RECONOCEDOR

# Selecciona el tipo de reconocedor que deseas usar
# Opción 1 (Recomendada): cv2.face.LBPHFaceRecognizer_create()
# Opción 2: cv2.face.FisherFaceRecognizer_create()
# Opción 3: cv2.face.EigenFaceRecognizer_create()

# Utilizaremos el LBPH por defecto. Para cambiar, solo descomenta el modelo
# que quieres usar y comenta los demás.

print("Cargando modelo OpenCV...")

# Modelo LBPH (Local Binary Patterns Histograms)
face_recognizer = cv2.face.FisherFaceRecognizer_create()

# Modelo FisherFace (Generalmente más lento, mejor en entornos controlados)
# face_recognizer = cv2.face.FisherFaceRecognizer_create()

# Modelo EigenFace (Más sensible a la luz, a veces menos preciso)
# face_recognizer = cv2.face.EigenFaceRecognizer_create()

try:
    # Cargar los datos del modelo entrenado
    face_recognizer.read(MODELO_OPENCV_PATH)
    print(f"Modelo cargado con éxito desde: {MODELO_OPENCV_PATH}")
except cv2.error as e:
    print(f"!!! ERROR: No se pudo cargar el modelo OpenCV desde {MODELO_OPENCV_PATH}")
    print("Asegúrate de que la ruta sea correcta y el archivo exista.")
    exit()


# --- 2. FUNCIÓN DE PREDICCIÓN CON IMAGEN OPENCV (FRAME) ---

def predict_frame(face_img):
    """
    Toma un frame de rostro de OpenCV (gris) y realiza la predicción.

    Args:
        face_img (np.array): La imagen del rostro detectado (escala de grises).

    Returns:
        tuple: (nombre_predicho, confianza)
    """

    # 1. Redimensionar para consistencia (aunque no siempre es estrictamente necesario
    # para LBPH, ayuda con Eigen/Fisher)
    # Los modelos de OpenCV suelen trabajar mejor con resoluciones bajas como 100x100
    # a menos que tu entrenamiento especificara otro tamaño.
    resized_face = cv2.resize(face_img, (100, 100), interpolation=cv2.INTER_LINEAR)

    # 2. Realizar la predicción
    # predict() devuelve el ID (0, 1, 2...) y la confianza.
    # La confianza baja significa mejor coincidencia (es una 'distancia').
    id_predicho, confianza = face_recognizer.predict(resized_face)

    # 3. Mapear ID a Nombre
    nombre_predicho = ID_TO_NAME.get(id_predicho, "Desconocido")

    # 4. Establecer un umbral de confianza (Tuning manual)
    # Estos valores dependen del modelo.
    # Para LBPH, un valor bajo (ej. < 60) es bueno.
    # Para Eigen/Fisher, los valores son muy diferentes.

    if confianza > 85:  # Ajusta este umbral si tienes muchos "Desconocido" o falsos positivos
        nombre_predicho = f"Desconocido ({confianza:.2f})"

    return nombre_predicho, confianza


# --- 3. BUCLE PRINCIPAL DE LA CÁMARA ---
cam = cv2.VideoCapture(1)  # Inicializa la cámara

while True:
    result, image = cam.read()

    if not result:
        print("No se detectó imagen de la cámara. Inténtalo de nuevo.")
        break

    # Convertir a gris para detección (Haar) y predicción (LBPH/Eigen/Fisher)
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detección de rostros
    # faces es una lista de tuplas (x, y, w, h)
    faces = face_classifier.detectMultiScale(gray_image, 1.1, 5, minSize=(80, 80))  # minSize aumentado para estabilidad

    # Procesar cada rostro detectado
    for (x, y, w, h) in faces:
        # Extraer el área del rostro en ESCALA DE GRISES
        face_frame_gray = gray_image[y:y + h, x:x + w]

        # Realizar la predicción
        nombre_predicho, confianza = predict_frame(face_frame_gray)

        # Dibujar el recuadro y el texto
        color = (255, 165, 0) if "Desconocido" in nombre_predicho else (
        0, 255, 0)  # Naranja si es desconocido, Verde si es conocido
        cv2.rectangle(image, (x, y), (x + w, y + h), color, 2)

        # Texto a mostrar (Nombre | Confianza)
        display_text = f"{nombre_predicho}"

        # Poner el nombre en la parte superior del recuadro
        cv2.putText(
            image,
            display_text,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

    # Mostrar el frame con los recuadros y nombres
    cv2.imshow("OpenCV Face Recognition", image)

    # Salir al presionar 'q'
    res = cv2.waitKey(1)
    if res == ord("q"):
        break

# Liberar la cámara y cerrar las ventanas
cam.release()
cv2.destroyAllWindows()