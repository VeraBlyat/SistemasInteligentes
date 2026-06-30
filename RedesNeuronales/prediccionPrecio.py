import numpy as np
#tercero es distancia al centro, primero tamaño de casa y el segundo el numero de habitaciones
X = np.array([
    [120, 3, 5],
    [80, 2, 10],
    [200, 4, 2],
    [150, 3, 7],
    [60, 1, 15],
    [100, 2, 12],
    [180, 4, 4],
    [90, 2, 8],
    [220, 5, 3],
    [130, 3, 6],
    [70, 1, 14],
    [160, 3, 5],
    [140, 3, 9]
], dtype=float)
#Salidas
y = np.array([
    [200],
    [120],
    [400],
    [250],
    [80],
    [100],
    [350],
    [150],
    [450],
    [220],
    [90],
    [280],
    [180]
], dtype=float)

#Tomamos el primer valor de nuestro axis
media_X = X.mean(axis=0)
desv_X = X.std(axis=0)
X = (X - media_X) / desv_X

np.random.seed(42)
W1 = np.random.randn(3, 10) #3 entradas - 10 ocultas
b1 = np.zeros((1, 10))
W2 = np.random.randn(10, 1) #10 ocultas - 1 salida
b2 = np.zeros((1, 1))


#Funcion de activacion relu
def relu(x):
    return np.maximum(0, x)

#Creamos matriz de unos y ceros
def relu_deriv(x):
    return (x > 0).astype(float)

lr = 0.003
for epoch in range (50000):
    z1 = X @ W1 + b1 #Los que van entrando
    a1 = relu(z1)
    z2 = a1 @ W2 + b2 #Los que van saliendo
    y_pred = z2

    #La razon por la que no hay a2, solo queremos saber el precio, solo queremos saber cuando vale esa neurona

    error = np.mean((y - y_pred) ** 2) #Aqui estamos al cuadrado, eliminamos numeros negativos, sacamos media del error
    derror = 2*(y_pred - y) / y.shape[0]

    dw2 = a1.T @ derror
    db2 = np.sum(derror, axis=0, keepdims=True)
    da1 = derror @ W2.T #Error en nuestras neuronas
    dz1 = da1 * relu_deriv(z1) #Cuales neuronas se estan entendiendo y cuales no
    dw1 = X.T @ dz1
    db1 = np.sum(dz1, axis=0, keepdims=True)

    W1 -= lr * dw1
    b1 -= lr * db1
    W2 -= lr * dw2
    b2 -= lr * db2

    if epoch % 200 == 0:
        print(f"Epoch {epoch}, error {error}")

nueva_casa = np.array([[120, 3, 5]], dtype=float)
nueva_casa = (nueva_casa - media_X) / desv_X

z1 = nueva_casa @ W1 + b1
a1 = relu(z1)
z2 = a1 @ W2 + b2
pred = z2

print("Precio estmiado: ", pred)