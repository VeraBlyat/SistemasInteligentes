import random

#Lista de 7 objetos con su nombre, peso y valor
objeto = [
    {"nombre" : "laptop",    "peso" : 5, "valor": 10},
    {"nombre" : "libros",    "peso" : 3, "valor": 3},
    {"nombre" : "botella",   "peso" : 2, "valor": 3},
    {"nombre" : "comida",    "peso" : 3, "valor": 3},
    {"nombre" : "cargador",  "peso" : 1, "valor": 5},
    {"nombre" : "ropa",      "peso" : 4, "valor": 4},
    {"nombre" : "medicinas", "peso" : 2, "valor": 7}
]

peso_maximo = 20
tamaño_individuo = len(objeto) #El tamaño del individuo es igual al numero de objetos

#Parametros que el usuario puede modificar
def EsNumero(mensaje):
    while True:
        entrada = input(mensaje)
        if entrada.isdigit():
            return int(entrada)
        else:
            print("No es un numero valido")

tamaño_poblacion = EsNumero("Dame el tamaño de la poblacion: ")
max_generacion = EsNumero("Dame el maximo de generaciones: ")
tamaño_torneo = EsNumero("Dame el tamaño del torneo: ")

while True:
    entrada = float(input("Da la tasa de mutacion (valores entre 0 y 1): "))
    if entrada < 1: #Si el valor es menor a 1, lo aceptamos
        tasa_mutacion = entrada
        break
    else:
        print("Ingresa un numero entre 0 y 1")


def generar_individuos():
    individuo = [] #Lista para nuestros 0 y 1
    for _ in range(tamaño_individuo): #For dentro del tamaño del individuo
        gen = random.randint(0, 1) #Elige aleatoriamente 0 (no llevar) o 1 (llevar)
        individuo.append(gen)
    return individuo #Retorna el individuo cuando se llama la funcion

def calcular_fitness(individuo):
    peso_total = 0 #Inicializamos el peso total en 0
    valor_total = 0 #Inicializamos el valor total en 0
    for i in range(tamaño_individuo): #For dentro del tamaño del individuo
        if individuo[i] == 1: #Si el gen es 1, el objeto esta en la mochila
            peso_total += objeto[i]["peso"] #Sumamos el peso del objeto
            valor_total += objeto[i]["valor"] #Sumamos el valor del objeto
    if peso_total > peso_maximo: #Si el peso supera el maximo, el fitness es 0
        return 0
    return valor_total #Retorna el valor total como fitness

def seleccionar_padres_torneo(poblacion):
    participantes = [] #Lista de participantes del torneo
    for _ in range(tamaño_torneo): #Elegimos individuos aleatorios segun el tamaño del torneo
        individuo = random.choice(poblacion)
        participantes.append(individuo)
    participantes_ordenados = sorted(participantes, key=calcular_fitness, reverse=True) #Ordenamos de mayor a menor fitness
    ganador = participantes_ordenados[0] #El ganador es el de mayor fitness
    return ganador #Retorna el ganador cuando se llama la funcion

def cruzar(padre1, padre2):
    hijo = [] #Inicializamos la lista
    for i in range(tamaño_individuo): #For dentro del tamaño del individuo
        if random.random() < 0.5: #Elegimos el gen del padre1 o padre2 con probabilidad 50/50
            hijo.append(padre1[i])
        else:
            hijo.append(padre2[i])
    return hijo #Retorna el hijo cuando se llama la funcion

def mutar(individuo):
    individuo_mutado = [] #Inicializamos la lista
    for i in range(tamaño_individuo): #For dentro del tamaño del individuo
        if random.random() < tasa_mutacion: #Si el numero random es menor a la tasa de mutacion, muta
            if individuo[i] == 0: #Si el gen es 0, lo cambiamos a 1
                individuo_mutado.append(1)
            else: #Si el gen es 1, lo cambiamos a 0
                individuo_mutado.append(0)
        else:
            individuo_mutado.append(individuo[i]) #Conservamos el gen original
    return individuo_mutado #Retorna el individuo mutado cuando se llama la funcion

def mostrar_mochila(individuo):
    peso_total = 0 #Inicializamos el peso total en 0
    valor_total = 0 #Inicializamos el valor total en 0
    print("\n-----Mejor solucion-----")
    print("\nObjetos seleccionados:")

    for i in range(tamaño_individuo): #For dentro del tamaño del individuo
        if individuo[i] == 1: #Si el gen es 1, el objeto esta en la mochila
            print(f"- {objeto[i]['nombre']}")
            peso_total += objeto[i]["peso"] #Sumamos el peso del objeto seleccionado
            valor_total += objeto[i]["valor"] #Sumamos el valor del objeto seleccionado

    print(f"Peso maximo: {peso_maximo} - Peso total: {peso_total}")
    print(f"Valor total: {valor_total}")
    print("\n----------------------------------------------")

#Proceso principal

#Generamos la poblacion inicial
poblacion = []
for _ in range(tamaño_poblacion):
    nuevo = generar_individuos()
    poblacion.append(nuevo)

#Aqui corremos cada generacion
for generacion in range(max_generacion):
    mejores = sorted(poblacion, key=calcular_fitness, reverse=True)
    mejor_individuo = mejores[0]
    fitness_max = calcular_fitness(mejor_individuo) #Calculamos su fitness
    print(f"Generacion {generacion} | Mejor: {mejor_individuo} | Fitness:{fitness_max:5f}")

    nueva_poblacion = []
    for _ in range(tamaño_poblacion):
        padre1 = seleccionar_padres_torneo(poblacion) 
        padre2 = seleccionar_padres_torneo(poblacion)
        hijo = cruzar(padre1, padre2)
        hijo_mutante = mutar(hijo)
        nueva_poblacion.append(hijo_mutante)
    poblacion = nueva_poblacion

mostrar_mochila(mejor_individuo) #Mostramos la mejor solucion al terminar