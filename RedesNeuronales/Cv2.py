import cv2
import os
import numpy as np

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split

RUTA_DATOS = r"/home/vera/Documents/RedesNeuronales"

IMAGEN_ANCHO = 64
IMAGEN_ALTO = 64

imagenes = []
etiquetas = []

for nombre_carpeta in os.listdir(RUTA_DATOS):
    ruta_carpeta = os.path.join(RUTA_DATOS, nombre_carpeta)
    if os.path.isdir(ruta_carpeta):
        for nombre_imagen in os.listdir(ruta_carpeta):
            ruta_imagen = os.path.join(ruta_carpeta,nombre_imagen)
            imagen = cv2.imread(ruta_imagen, cv2.IMREAD_GRAYSCALE)
            if imagen is not None:
                imagen = cv2.resize(imagen, (IMAGEN_ALTO, IMAGEN_ANCHO))
                imagen = imagen/255.0
                imagenes.append(imagen)
                etiquetas.append(int(nombre_carpeta))
            
imagenes = np.array(imagenes).reshape(-1,IMAGEN_ALTO,IMAGEN_ANCHO,1)
etiquetas = to_categorical(etiquetas, num_classes = 10)

print(f"Total images loaded: {len(imagenes)}")
print(f"Total labels loaded: {len(etiquetas)}")

x_Entrenamiento, x_Prueba, y_Entrenamiento, y_Prueba = train_test_split (imagenes, etiquetas, test_size = 0.2, random_state = 42)


modelo = Sequential()
modelo.add(Conv2D(32, kernel_size=(3, 3), activation='relu', input_shape=(IMAGEN_ALTO,IMAGEN_ANCHO, 1)))
modelo.add(MaxPooling2D(pool_size=(2, 2)))
modelo.add(Conv2D(64, kernel_size=(3, 3), activation='relu'))
modelo.add(MaxPooling2D(pool_size=(2, 2)))
modelo.add(Flatten())
modelo.add(Dense(128, activation='relu'))
modelo.add(Dense(10, activation='softmax'))
modelo.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

modelo.fit(x_Entrenamiento, y_Entrenamiento, epochs=10, batch_size = 32, validation_data=(x_Prueba, y_Prueba))
modelo.save(r"/home/vera/Documents/RedesNeuronales.keras")
print("Modelo guardado")