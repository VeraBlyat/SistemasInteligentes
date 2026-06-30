import cv2
import os
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.regularizers import l2
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.preprocessing.image import ImageDataGenerator
RUTA_DATOS = r"/home/vera/Documents/RedesNeuronales/Reconocimiento de rostros/my_images"

ancho=256
alto=256

imagenes=[]
nombres=[]
etiquetas=[]

for nombre_persona in os.listdir(RUTA_DATOS):
    ruta_persona = os.path.join(RUTA_DATOS, nombre_persona)
    if os.path.isdir(ruta_persona):
        nombres.append(nombre_persona)
        for archivo in os.listdir(ruta_persona):
            ruta_archivo = os.path.join(ruta_persona, archivo_imagen)
            imagen = cv2.imread(ruta_archivo)
            if imagen is not None:
                imagen = cv2.resize(imagen, (ancho, alto))
                imagen = imagen / 255.0
                imagenes.append(imagen)
                etiquetas.append(nombre_persona)

imagenes = np.array(imagenes)
etiquetas = np.array(etiquetas)

label_encoder = LabelEncoder()
etiquetas_numericas = label_encoder.fit_transform(etiquetas)
etiquetas_categoricas = to_categorical(etiquetas_numericas)

X_train, X_test, y_train, y_test = train_test_split(imagenes, etiquetas_categoricas, test_size=0.2, random_state=42)

modelo = Sequential()
modelo.add(Conv2D(64, kernel_size=(3,3), activation='relu', input_shape=(ancho, alto, 3))) #Aplica un filtro a 
modelo.add(MaxPooling2D(pool_size=(2,2)))
modelo.add(Conv2D(128,kernel_size=(3,3), activation='relu'))
modelo.add(MaxPooling2D(pool_size=(2,2)))
modelo.add(Flatten())
modelo.add(Dense(256, activation='relu', kernel_regularizer=12(0.005))) #Como vamos conectar nuestras neuronas, con el relu, eliminamos numeros negativos a nuestras neuronas, kernel regularizer lo usamos para ajustar nuestra tasa de aprendizaje
modelo.add(Dropout(0.5)) #Apagar neuronas de manera aleatoria
modelo.add(Dense(len(nombres), activation='softmax'))
modelo.compile(optimizer='adamax', loss='categorical_crossentropy', metrics='accuracy') #Como va a ser compilado el modelos

datagen = ImageDataGenerator(
    rotation_range = 20,
    width_shift_range = 0.2,
    horizontal_shift_range = 0.2,
    horizontal_flip = True
)

early_stop = EarlyStopping(monitor='val_loss', patience = 20, restore_best_weights = True)
modelo.fit(datagen.flow(x_train, y_train, batch_size = 32), epochs= 100, validation_data = (x_test, y_test), callbacks = [early_stop])

modelo.save("Modelo_rostros.keras")
np.save("Clases.npy", label_encoder.classes_)
print("se acavoid")