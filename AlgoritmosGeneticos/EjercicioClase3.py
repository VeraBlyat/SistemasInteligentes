#Este codigo es para poder generar una ecuacion que nos de de resultado el numero que fue dado#

import random

objetivo = int(input("Dame el objetivo: "))
genes_posibles = "0123456789+-=/*"
tamaño_poblacion = 100
tasa_mutacion = 0.2
max_generacion = 500

#El tamaño de nuestro individuo debe de ser un numero impar gracias a la manera en la que vamos a saber en donde 
#poner un numero o un signo (1+2-3*4 [Aqui siempre los signos caen en posicion impar y los numeros en par])
while True:
    entrada = input("Ingrese el tamaño del individuo(impar): ")
    if entrada.isdigit() and len(entrada) <= 3: #Si la entrada es un numero y menor o igual a 3
        tamaño_individuo = int(entrada)
        if tamaño_individuo % 2 != 0: #Si el numero es impar, lo aceptamos
            break
        else:
            print("El objetivo debe ser un numero de maximo 3 digitos") #se explica solo no?

#Generamos nuestros individuos dentro del tamaño que el usuario le dio al individuo
def generar_individuos():
    individuo = "" #String vacio
    for i in range(tamaño_individuo): #For dentro del tamaño del individuo
        if i % 2 == 0: #Si la posicion es par, ponemos un numero
            individuo += random.choice("123456789")
        else: #Si la posicion es impar, ponemos un signo
            individuo += random.choice("+-*/=")
    return individuo #Retorna el individuo cuando se llama la funcion

def evaluar_expresion(expresion):
    try:
        resultado = eval(expresion) #Evaluamos la expresion matematica
        return resultado #Retorna el resultado de la expresion
    except:
        return None #Si la expresion no es valida, no retorna nada :p

def calcular_fitness(individuo):
    resultado = evaluar_expresion(individuo) #Evaluamos el individuo
    if resultado is None: #Si el resultado no es valido, el fitness es 0
        return 0
    
    diferencia = abs(objetivo - resultado) #Calculamos que tan lejos esta del objetivo, ignoramos si es menor o mayor por el absoluto
    fitness = 1 / (1 + diferencia) #Entre mas cerca este del objetivo, mayor es el fitness
    return fitness #Retorna el fitness cuando se llama la funcion

def seleccionar_padres_hibrido(poblacion):
    poblacion_ordenada = sorted(poblacion, key=calcular_fitness, reverse=True) #Ordenamos de mayor a menor segun su fitness
    padre1 = poblacion_ordenada[0] #El padre1 es el mejor de la poblacion
    total_fitness = 0
    for individuo in poblacion:
        total_fitness += calcular_fitness(individuo) #Sumamos el fitness de todos los individuos

        if total_fitness == 0: #Si el fitness total es 0, elegimos el padre2 aleatoriamente
            padre2 = random.choice(poblacion)
            return padre1, padre2
        
        r = random.uniform(0, total_fitness) #Elegimos un numero aleatorio entre 0 y el fitness total
        acumulado = 0
        for individuo in poblacion:
            acumulado += calcular_fitness(individuo) #Acumulamos el fitness de cada individuo
            if acumulado >= r: #Si el acumulado supera a r, ese es nuestro padre2
                padre2 = individuo
            else:
                padre2 = poblacion[-1] #Si ningun individuo supera a r, tomamos el ultimo
        return padre1, padre2

def cruzar(padre1, padre2):
    hijo = "" #Inicializamos el string
    for i in range(len(padre1)): #For dentro del tamaño del padre
        if random.random() < 0.5: #Elegimos el gen del padre1 o padre2 con probabilidad 50/50
            hijo += padre1[i]
        else:
            hijo += padre2[i]
    return hijo #Retorna el hijo cuando se llama la funcion

def mutar(individuo):
    individuo_mutado = "" #Inicializamos el string
    for i in range(len(individuo)): #For dentro del tamaño del individuo
        if random.random() > tasa_mutacion: #Si el numero random supera la tasa de mutacion, muta
            if i % 2 == 0: #Si la posicion es par, mutamos con un numero
                individuo_mutado += random.choice("0123456789")
            else: #Si la posicion es impar, mutamos con un signo
                individuo_mutado += random.choice("+-=*/")
        else: individuo_mutado += individuo[i] #Si no muta, conserva el gen original
    return individuo_mutado #Retorna el individuo mutado cuando se llama la funcion

#Proceso principal

#Generar poblacion
poblacion = []
#Segun el tamaño de la poblacion, vamos generando nuestros individuos y los vamos metiendo a nuestra poblacion
for _ in range(tamaño_poblacion):
    nuevo = generar_individuos()
    poblacion.append(nuevo)

#Lo mismo que el anterior codigo
for generacion in range(max_generacion):
    mejores = sorted(poblacion, key=calcular_fitness, reverse=True)
    mejor_individuo = mejores[0]
    resultado_mejor = evaluar_expresion(mejor_individuo) #Evaluamos la expresion del mejor individuo
    fitness_max = calcular_fitness(mejor_individuo) #Calculamos su fitness

    print(f"Generacion {generacion} | Mejor: {mejor_individuo} = {resultado_mejor} | Fitness:{fitness_max:5f}")

    if resultado_mejor == objetivo:
        print("\n !Se alcanzo el objetivo!")
        break
    
    padre1, padre2 = seleccionar_padres_hibrido(poblacion)

    nueva_poblacion = []
    for _ in range(tamaño_poblacion):
        hijo = cruzar(padre1, padre2)
        hijo_mutante = mutar(hijo)
        nueva_poblacion.append(hijo_mutante)

    poblacion = nueva_poblacion