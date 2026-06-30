import numpy as np

x = np.array([[0,0], [0,1], [1,0], [1,1]])
y = np.array([0,0,0,1])

w = np.random.rand(2) #Creamos matriz de 2x1 (Porque tenemos 2 entradas y queremos una salida)
b = np.random.rand(1) #Creamos nuestro peso
lr = 0.2 #Que tanto va a aprender

print("Pesos iniciales: ", w, "y ", b)

#Cuanto tiempo se entrena
for epoch in range(50):
    for i in range(len(x)):
        z = np.dot(x[i], w) + b #Z es solo el resultado, no nuestra neurona, hacemos punto cruz entre el peso de nuestra matriz y x[i], sale una matriz de 1x1

        #Funcion para activar nuestra neurona
        if z > 0.5:
            y_pred = 1
        else:
            y_pred = 0

        error = y[i] - y_pred #Creamos nuestro error, si es negativo o positivo, tenemos que acercarnos mas al cero
        w += lr * error * x[i] #Sumas al peso la tasa de aprendizaje por el error, el peso depende de la entrada y por eso la multiplicamos. Tasa de aprendizaje es los pasos que debemos de tomar
        b += lr * error

print("Pesos finales: ", w, "Bias: ", b)

#
for i in range(len(x)):
    z = np.dot(x[i], w) + b
    if z > 0.5:
        y_pred = 1
    else:
        y_pred = 0
    print(f"Entrada: {x[i]} | | | Salida: {y_pred}")

def predecir(x):
    z = np.dot(x, w) + b
    if z > 0.5:
        y_pred = 1
    else:
        y_pred = 0
nuevo = np.array([1,1])
print(f"Dato ingresado: {nuevo} -> Prediccion: {predecir(nuevo)}")