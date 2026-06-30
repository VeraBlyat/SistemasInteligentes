import random

def Esnumero(a):
    while True:
        entrada = input(a)
        if entrada.isdigit():
            return int(entrada)
        else:
            print("No es numero")


def generar_individuos():
    individuo = "" #String vacio
    for _ in range (tamaño_objetivo): #For por la cantidad de veces dichas (4)
        gen = random.choice(genes_posibles) #Elige un char aleatorio desde la lista de genes_posibles 
        individuo += gen #Regresa los char a individuo
    return individuo #Regresa el string individuo cuando se llama la funcion

def calcular_fitness(individuo):
    contador = 0 #Inicializamos el contador a 0
    for i in range (tamaño_objetivo): #For en el rango del tamaño del objetivo
        if individuo[i] == objetivo[i]: #Si el caracter es igual a uno del objetivo
            contador += 1 #Uno mas al contador
    return contador #Retorna el contador

def seleccionar_padres_ruleta_elitismo(poblacion): #Aqui solo se seleccionan los primeros 2 de nuestra poblacion
    poblacion_ordenada = sorted(poblacion, key=calcular_fitness, reverse=True)
    return poblacion_ordenada[0], poblacion_ordenada[1]

def cruzar(padre1, padre2): #Lo mismo que en codigos anteriores
    hijo = ""
    for i in range(tamaño_objetivo):
        if random.random() < 0.5:
            hijo += padre1[i]
        else:
            hijo += padre2[i]
    return hijo

def mutar(individuo): #Lo mismo igual
    individuo_mutado = ""
    for i in range (tamaño_objetivo):
        if random.random() > tasa_mutacion:
            individuo_mutado += random.choice(genes_posibles)
        else:
            individuo_mutado += individuo[i]
    return individuo_mutado


#Proceso
objetivo = input("Dame un objetivo: ") #Pedimos al usuario el objetivo
tamaño_objetivo = len(objetivo)
genes_posibles = "abcdefghijklmñnopqrstuvwxyz"
tamaño_poblacion = Esnumero("Dame un tamaño de poblacion: ")
max_generacion = Esnumero("Dame un tamaño de generaciones: ")
while True:
    entrada= float(input("Da la tasa de mutacion (Valores entre 0 y 1): "))
    if entrada < 1:
        tasa_mutacion = entrada
        break
    else:
        print("Ingresa un numero entre 0 y 1")

#Lo mismo que el codigo anterior
poblacion = []
for _ in range(tamaño_objetivo):
    nuevo = generar_individuos()
    poblacion.append(nuevo)

for generacion in range(max_generacion):
    mejores = sorted(poblacion, key=calcular_fitness, reverse=True)
    mejor_individuo = mejores[0]
    fitness_max = calcular_fitness(mejor_individuo)

    print(f"Generacion {generacion} | Mejor: {mejor_individuo} | Fitness:{fitness_max}")

    if mejor_individuo == objetivo:
        print("\n !Se alcanzo el objetivo!")
        break

    padre1, padre2 = seleccionar_padres_ruleta_elitismo(poblacion)

    nueva_poblacion = []
    for _ in range (tamaño_poblacion):
        hijo = cruzar(padre1, padre2)
        hijo_mutante = mutar(hijo)
        nueva_poblacion.append(hijo_mutante)

    poblacion = nueva_poblacion