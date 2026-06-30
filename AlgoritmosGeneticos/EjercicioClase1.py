import random

#Parametros
objetivo = "dante"
tamaño_objetivo = 5
genes_posibles = "abcdefghijklmñnopqrstuvwxyzABCDEFGHIJKLMÑNOPQRSTUVWXYZ0123456789"
tamaño_poblacion = 100
tasa_mutacion = 0.2
max_generacion = 500




#Funciones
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

def seleccionar_padres_ruleta(poblacion):
    total_fitness = 0 #Inicializamos en 0 nuestro fitness
    for individuo in poblacion: #For en cada individuo del la poblacion
        total_fitness += calcular_fitness(individuo) #Mete el contador del calcular_fitness a nuestro total_fitness

    if total_fitness == 0: #Si nuestro total_fitness es 0 (por alguna razon)
        #Elige los padres de manera aleatoria dentro de la poblacion
        padre1 = random.choice(poblacion)
        padre2 = random.choice(poblacion)
        return padre1, padre2 #Retorna los padres

    def elegir_padre():
        r = random.uniform(0,total_fitness) #Elige nuestra r del rango de 0 al rango del fitness
        acumulado = 0
        for individuo in poblacion: 
            acumulado += calcular_fitness(individuo) #Suma al acumulado el fitness del individuo

            #Si el acumulado es mayor o igual a la r, te retorna el individuo
            if acumulado >= r: 
                return individuo
    
    #Eliges los padres
    padre1= elegir_padre()
    padre2= elegir_padre()
    return padre1, padre2

def cruzar(padre1, padre2):
    hijo = "" #Inicias tu string
    for i in range(tamaño_objetivo): #En el rango del tamaño_objetivo
        #Elegimos los elegimos con una probabilidad 50/50
        if random.random() < 0.5:
            hijo += padre1[i]
        else:
            hijo += padre2[i]
    return hijo

def mutar(individuo):
    individuo_mutado = "" #Inicializas el string
    for i in range (tamaño_objetivo):
        if random.random() < tasa_mutacion: #Si el numero random es menor a la tasa de mutacion
            individuo_mutado += random.choice(genes_posibles) #Agregas al individuo mutado uno de los genes posibles de forma aleatoria
        else:
            individuo_mutado += individuo[i] #Aqui simplemente pasas el char del individuo, no haces nada mas
    return individuo_mutado

#Proceso principal
poblacion = [] #Creas la poblacion
for _ in range(tamaño_objetivo): 
    nuevo = generar_individuos() 
    poblacion.append(nuevo) #Metes los individuos a la poblacion

for generacion in range(max_generacion): #Por cada generacion hasta la max de generaciones
    mejores = sorted(poblacion, key=calcular_fitness, reverse=True) #Sorteas de mayor a menor
    mejor_individuo = mejores[0] #Eliges el primero, osea el mejor
    fitness_max = calcular_fitness(mejor_individuo) #Calculas su fitness

    print(f"Generacion {generacion} | Mejor: {mejor_individuo} | Fitness:{fitness_max}")

    if mejor_individuo == objetivo: #Si el mejor individuo es igual al objetivo pues ya la armaste
        print("\n !Se alcanzo el objetivo!")
        break

    padre1, padre2 = seleccionar_padres_ruleta(poblacion) #Tomas tu padre1 y padre2 usando la funcion de seleccionar padres

    nueva_poblacion = [] #Generas una nueva poblacion para hacer tu siguiente generacion
    for _ in range (tamaño_poblacion):
        hijo = cruzar(padre1, padre2) #Generamos a nuestro hijo
        hijo_mutante = mutar(hijo) #Mutamos a nuestro chamaco
        nueva_poblacion.append(hijo_mutante) #Lo metemos a la nueva poblacion

    poblacion = nueva_poblacion #Hacemos que nuestra poblacion original sea la nueva poblacion y asi sigue hasta que se generen todas nuestras generaciones