import numpy as np
x = np.array([[0,0], [1,1], [2,2], [3,3], [4,4], [5,5]])
y = np.array([[0],[0],[0],[1],[1], [1]])
np.random.seed(1)

w1 = np.random.randn(2,3)
b1 = np.zeros((1, 3)) #Bias

w2 = np.random.randn(3,1)
b2 = np.zeros((1,1))

def sigmoid(x): #Para saber si nuestros valores estan entre 0 y 1
    return 1/(1 + np.exp(-x)) #Funcion de activacion de las neuronas

def sigmoid_deriv(x): #Funcion respecto al tiempo
    return x*(1-x)

lr = 0.1
epochs = 500

for epoch in range(epochs):
    z1 = np.dot(x, w1) + b1 #Las z son resultados
    a1 = sigmoid(z1) #Generamos nuestra neurona, nuestra primera capa oculta

    z2 = np.dot(a1, w2) + b2
    a2 = sigmoid(z2) #Salida final

    print("Salida predicha: ", "\n", a2)
    print("Salida predicha: ", "\n", y)

    error = y - a2 #Nos dice hacia donde corregirnos, cuando 'y' (nuestas salidas) y 'a2' (las salidas que vamos a predecir) son iguales

    d2 = error * sigmoid_deriv(a2) #El error de nuestro resultado
    d1 = np.dot(d2, w2.T) * sigmoid_deriv(a1) #El error de las neuronas que tiene cada una de las entradas, de nuestras capas (Retropropagacion)

    w2 += lr * np.dot(a1.T, d2)
    b2 += lr * np.sum(d2, axis = 0, keepdims= True)

    w1 += lr * np.dot(x.T, d1) #d1 es el error de mis neuronas
    b1 += lr * np.sum(d1, axis=0, keepdims=True)

print(f"Predicciones finales: {a2.round(3)}")

def predecir(x):
    z1 = np.dot(x, w1) + b1
    a1 = sigmoid(z1)
    z2 = np.dot(x, w1) + b2
    a2 = sigmoid(z2)
    return a2

nuevos = np.array([[4.6, 3.1], [2.3, 2.3], [2, 4]])

for punto in nuevos:
    resultado = predecir(punto.reshape(1,2))
    clase = "Lejos" if resultado > 0.5 else "Cerca"
    print(f"Punto {punto} -> Prob: {resultado.round(3)} -> {clase}")