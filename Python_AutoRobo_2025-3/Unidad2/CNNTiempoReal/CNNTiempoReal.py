import cv2  # OpenCV
import numpy as np
import os
from keras.models import load_model

# --- 1. CONFIGURACIÓN DEL MODELO Y CLASES ---
alto, largo = 300, 300
modelo_path = "../CNN/models/model.keras"
pesos_path = '../CNN/models/pesos.weights.h5'

# Las clases deben coincidir con el orden de entrenamiento (0:Victor, 1:Natalia, ...)
clases = {
    0: 'Victor',
    1: 'Natalia',
    2: 'Uriel',
}

# --- 2. CARGA DEL MODELO ---
print("Cargando modelo y pesos...")
try:
    cnn = load_model(modelo_path)
    cnn.load_weights(pesos_path)
    print("Modelo cargado exitosamente.")
except Exception as e:
    print(f"Error al cargar el modelo: {e}")
    exit()

# Clasificador para detección facial de OpenCV
face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


# --- 3. FUNCIÓN DE PREDICCIÓN ADAPTADA ---
# Esta función ahora toma un arreglo numpy (la imagen de la cara)
def predict_frame(face_image_array):
    # 1. Redimensionar y convertir a escala de grises (preprocesamiento del modelo)
    imagen_procesada = cv2.resize(face_image_array, (alto, largo), interpolation=cv2.INTER_CUBIC)

    # El modelo fue entrenado en escala de grises, así que convertimos si la imagen de entrada no lo está
    if len(imagen_procesada.shape) == 3 and imagen_procesada.shape[2] == 3:
        imagen_procesada = cv2.cvtColor(imagen_procesada, cv2.COLOR_BGR2GRAY)

    # Convertir a float32 y normalizar (si tu entrenamiento lo requirió, lo cual es común)
    # Aquí asumimos que Keras ya maneja el rango de 0-255 internamente o que la normalización es opcional
    imagen_procesada = imagen_procesada.astype('float32') / 255.0

    # 2. Agregar dimensiones: [batch_size, alto, largo, canales(1 para gris)]
    # Usamos np.newaxis o np.expand_dims
    imagen_procesada = imagen_procesada[np.newaxis, ..., np.newaxis]

    # 3. Predecir
    arreglo = cnn.predict(imagen_procesada, verbose=0)
    resultado = arreglo[0]
    respuesta = np.argmax(resultado)
    confianza = np.max(resultado)  # Obtener la confianza de la predicción

    # 4. Obtener nombre y confianza
    nombre = clases.get(respuesta, 'Desconocido')

    return nombre, confianza


# --- 4. FUNCIÓN PRINCIPAL DE CAPTURA Y PREDICCIÓN ---
def run_real_time_prediction():
    cam = cv2.VideoCapture(1)
    print("Abriendo cámara. Presiona 'q' para salir.")

    while True:
        result, frame = cam.read()
        if not result:
            print("No se pudo leer el frame de la cámara.")
            break

        # Convertir a gris para la detección de caras (más rápido y preciso)
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detectar caras
        faces = face_classifier.detectMultiScale(
            gray_frame,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(100, 100)  # Ajusta el tamaño mínimo de la cara
        )

        for (x, y, w, h) in faces:
            # 1. Extraer la cara (usando el frame original a color para mejor calidad si es necesario,
            # aunque el modelo solo necesita gris)
            face_img_bgr = frame[y:y + h, x:x + w]

            # 2. Llamar a la función de predicción
            nombre_predicho, confianza = predict_frame(face_img_bgr)

            # 3. Dibujar el recuadro y el texto
            color = (0, 255, 0)  # Verde
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

            texto = f"{nombre_predicho} ({confianza:.2f})"
            cv2.putText(frame, texto, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2, cv2.LINE_AA)

        # Mostrar el frame
        cv2.imshow("Reconocimiento Facial en Tiempo Real", frame)

        # Salir con la tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Liberar la cámara y cerrar ventanas
    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_real_time_prediction()