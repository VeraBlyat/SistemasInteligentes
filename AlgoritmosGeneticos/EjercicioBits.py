import random

def generar_individuos():
    individuo = [] #Lista para nuestros 0 y 1
    for _ in range (tamaño_objetivo): #For por la cantidad de veces dichas (4)
        gen = random.choice(genes_posibles) #Elige un numero aleatorio desde la lista de genes_posibles
        individuo.append(gen) #Agrega el numero al individuo
    return individuo #Regresa la lista individuo cuando se llama la funcion

def calcular_fitness(individuo):
    contador = 0 #Inicializamos nuestro contador (fitness)
    for i in range (tamaño_objetivo): #For dentro del rango del tamaño del objetivo
        if individuo[i] == 1: #Si un numero dentro de nuestro individuo es igual al objetivo: 
            contador += 1 #Le ponemos uno mas a nuestro contador (fitness)
    return contador #Cuando llamas la funcion, manda el contador (fitness)

def seleccionar_padres_ruleta_elitismo(poblacion):
    poblacion_ordenada = sorted(poblacion, key=calcular_fitness, reverse=True) #Sorteamos nuestra poblacion de mayor a menos segun nuestro fitness
    return poblacion_ordenada[0], poblacion_ordenada[1] #Retorna los primeros 2 de la lista

def cruzar(padre1, padre2):
    hijo = [] #Creamos nuestro hijo
    for i in range(tamaño_objetivo): #For dentro del tamaño del objetivo
        if random.random() < 0.5: #Si el tamaño del objetivo es menor a 0.5
            hijo.append(padre1[i]) #Al hijo dale el gen del padre1
        else:
            hijo.append(padre2[i]) #Si no, dale el gen del padre 2
    return hijo

def mutar(individuo):
    individuo_mutado = [] #Creamos nuestro individuo mutado
    for i in range (tamaño_objetivo): #For dentro del tamaño del objetivo
        if random.random() < tasa_mutacion: #Si nuestro numero random es menor a la tasa de mutacion, muta
            individuo_mutado.append(random.choice(genes_posibles)) #Dale al individuo mutado un gen aleatorio (0 o 1)
        else:
            individuo_mutado.append(individuo[i]) #Si no, conserva el gen original
    return individuo_mutado #Retorna el individuo mutado cuando se llama la funcion



#Para saber que ya llegamos a nuestro objetivo, debemos de comparar nuestro fitness con el tamaño de el objetivo


#Proceso
tamaño_objetivo = int(input("Dame el tamaño del individuo: "))
tamaño_poblacion = 200
genes_posibles = [0, 1]
max_generacion = int(input("Dame el numero de generaciones: "))

#El usuario elige la tasa de mutacion
while True:
    entrada= float(input("Da la tasa de mutacion (Valores entre 0 y 1): "))
    if entrada < 1: #La entrada debe de ser menos de 1
        tasa_mutacion = entrada
        break
    else:
        print("Ingresa un numero entre 0 y 1")


#Parte del codigo anterior
poblacion = []
for _ in range(tamaño_poblacion):
    nuevo = generar_individuos()
    poblacion.append(nuevo)

for generacion in range(max_generacion):
    mejores = sorted(poblacion, key=calcular_fitness, reverse=True)
    mejor_individuo = mejores[0]
    fitness_max = calcular_fitness(mejor_individuo)

    print(f"Generacion {generacion} | Mejor: {mejor_individuo} | Fitness:{fitness_max}")

    padre1, padre2 = seleccionar_padres_ruleta_elitismo(poblacion)

    nueva_poblacion = []
    for _ in range(tamaño_poblacion):
        hijo = cruzar(padre1, padre2)
        hijo_mutante = mutar(hijo)
        nueva_poblacion.append(hijo_mutante)

    poblacion = nueva_poblacion

    mejores = sorted(poblacion, key=calcular_fitness, reverse=True)
    mejor_individuo = mejores[0]
    fitness_max = calcular_fitness(mejor_individuo)

    if fitness_max == tamaño_objetivo:  # Si el fitness es igual al tamaño, todos los genes son 1
        print(f"Generacion {generacion + 1} | Mejor: {mejor_individuo} | Fitness:{fitness_max}")
        print("\n!Se alcanzo el objetivo!")
        print("Objetivo:", mejor_individuo)
        break