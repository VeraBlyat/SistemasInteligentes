import numpy as np
import cv2
from tensorflow.keras.models import load_model

modelo = load_model(r"/home/vera/Documents/RedesNeuronales/RedesNeuronales.keras")
IMAGEN_ALTO = 64
IMAGEN_ANCHO = 64

camara = cv2.VideoCapture(0)

while True:
    correcto, frame = camara.read()
    if not correcto:
        break
    x_inicio = 100
    y_inicio = 100
    ancho = 200
    alto = 200
    cv2.rectangle(frame,(x_inicio, y_inicio), (x_inicio+ancho, y_inicio+ancho), (255, 0, 0), 2)
    recorte= frame[x_inicio:y_inicio+ancho, y_inicio:y_inicio+alto]
    gris = cv2.cvtColor(recorte, cv2.COLOR_BGR2GRAY)
    redimensionado = cv2.resize(gris, (IMAGEN_ALTO, IMAGEN_ANCHO))
    normalizado = redimensionado / 255
    entrada = normalizado.reshape(1, IMAGEN_ALTO, IMAGEN_ANCHO, 1)
    prediccion = modelo.predict(entrada)
    numero = np.argmax(prediccion)
    texto = f"Numero {numero}"
    cv2.putText(frame, texto, (x_inicio, y_inicio-10), cv2.font, 1, (0, 255, 0), 2)
    cv2.imshow("Reconocimiento en vivo", frame)
    if cv2.waitKey(1) == 27:
        break

    camara.release()
    cv2.destroyAllWindows()