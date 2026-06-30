import pygame
import math
import random

#Parametros de la ventana
ancho = 500
alto = 400
pygame.init()
screen = pygame.display.set_mode((ancho, alto))
pygame.display.set_caption("Algoritmo Genetico - Llegar a la Meta")
clock = pygame.time.Clock()

#Parametros del algoritmo genetico
tam_poblacion = 2000
generaciones = 800
tasa_mutacion = 0.1
paso = 10
longitud_individuo = 100
genes = ["UP", "DOWN", "LEFT", "RIGHT"]

#Posicion de inicio y meta
start_x = 0
start_y = 0
goal_x = 450
goal_y = 350
tam_meta = 10

def crear_individuo():
    individuo = [] #Lista para nuestras direcciones
    for _ in range(longitud_individuo): #For dentro de la longitud del individuo
        direccion = random.choice(genes) #Elegimos una direccion aleatoria
        individuo.append(direccion)
    return individuo #Retorna el individuo cuando se llama la funcion

def crear_poblacion():
    poblacion = [] #Inicializamos la lista de la poblacion
    for _ in range(tam_poblacion): #For dentro del tamaño de la poblacion
        individuo = crear_individuo() #Creamos un individuo
        poblacion.append(individuo) #Lo metemos a la poblacion
    return poblacion #Retorna la poblacion cuando se llama la funcion

def fitness(individuo):
    x = start_x #Iniciamos en la posicion de inicio
    y = start_y

    for movimiento in individuo: #Simulamos cada movimiento del individuo
        if movimiento == "UP":
            y -= paso
        elif movimiento == "DOWN":
            y += paso
        elif movimiento == "LEFT":
            x -= paso
        elif movimiento == "RIGHT":
            x += paso
    distancia_final = math.hypot(x - goal_x, y - goal_y) #Calculamos la distancia a la meta
    return distancia_final #Retorna la distancia final (entre menor, mejor)

def obtener_posicion_final(individuo):
    x = start_x #Iniciamos en la posicion de inicio
    y = start_y

    for movimiento in individuo: #Simulamos cada movimiento del individuo
        if movimiento == "UP":
            y -= paso
        elif movimiento == "DOWN":
            y += paso
        elif movimiento == "LEFT":
            x -= paso
        elif movimiento == "RIGHT":
            x += paso
    return (x, y) #Retorna las coordenadas finales del individuo

def seleccion(poblacion):
    poblacion = sorted(poblacion, key=fitness) #Ordenamos de menor a mayor distancia
    padre1 = poblacion[0] #El padre1 es el de menor distancia (mejor)
    padre2 = poblacion[1] #El padre2 es el segundo mejor
    return padre1, padre2 #Retorna los dos mejores como padres

def cruzar(p1, p2):
    hijo = [] #Inicializamos la lista
    punto = random.randint(1, len(p1) - 1) #Elegimos un punto de cruce aleatorio

    if random.random() < 0.5: #Con probabilidad 50/50 decidimos quien va primero
        for i in range(punto): #Tomamos la primera parte del padre1
            hijo.append(p1[i])
        for i in range(punto, len(p2)): #Tomamos la segunda parte del padre2
            hijo.append(p2[i])
    else:
        for i in range(punto): #Tomamos la primera parte del padre2
            hijo.append(p2[i])
        for i in range(punto, len(p1)): #Tomamos la segunda parte del padre1
            hijo.append(p1[i])
    return hijo #Retorna el hijo cuando se llama la funcion

def mutar(individuo):
    individuo_mutado = [] #Inicializamos la lista
    for gen in range(len(individuo)): #For dentro del tamaño del individuo
        if random.random() < tasa_mutacion: #Si el numero random es menor a la tasa de mutacion, muta
            nuevo_movimiento = random.choice(genes) #Elegimos una direccion aleatoria
            individuo_mutado.append(nuevo_movimiento)
        else:
            individuo_mutado.append(individuo[gen]) #Conservamos el gen original
    return individuo_mutado #Retorna el individuo mutado cuando se llama la funcion

#Proceso principal

poblacion = crear_poblacion() #Creamos la poblacion inicial
running = True

for generacion in range(generaciones): #Corremos cada generacion
    for event in pygame.event.get(): #Revisamos si el usuario cierra la ventana
        if event.type == pygame.QUIT:
            running = False

    if not running: #Si el usuario cerro la ventana, terminamos
        break

    poblacion = sorted(poblacion, key=fitness) #Ordenamos de menor a mayor distancia
    mejor = poblacion[0] #Elegimos el mejor individuo
    mejor_fit = fitness(mejor) #Calculamos su fitness
    coords_finales = obtener_posicion_final(mejor) #Obtenemos sus coordenadas finales
    padre1, padre2 = seleccion(poblacion) #Seleccionamos los padres

    nueva_poblacion = []
    for _ in range(tam_poblacion):
        hijo = cruzar(padre1, padre2) #Generamos al hijo
        hijo_mutado = mutar(hijo) #Mutamos al hijo
        nueva_poblacion.append(hijo_mutado) #Lo metemos a la nueva poblacion

    poblacion = nueva_poblacion #La nueva poblacion reemplaza a la anterior

    #Dibujamos la pantalla
    screen.fill((255, 255, 255)) #Fondo blanco
    pygame.draw.circle(
        screen,
        (255, 0, 0), #Color rojo para la meta
        (goal_x, goal_y),
        tam_meta
    )

    #Calculamos la trayectoria del mejor individuo
    x = start_x
    y = start_y
    trayectoria = [(x, y)]
    
    for movimiento in mejor: #Simulamos cada movimiento para trazar la ruta
        if movimiento == "UP":
            y -= paso
        elif movimiento == "DOWN":
            y += paso
        elif movimiento == "LEFT":
            x -= paso
        elif movimiento == "RIGHT":
            x += paso
        trayectoria.append((x, y))

    pygame.draw.lines(
        screen,
        (0, 0, 255), #Color azul para la trayectoria
        False,
        trayectoria,
        2
    )

    pygame.display.flip() #Actualizamos la pantalla
    clock.tick(60) #Limitamos a 60 fps

    print(f"Generacion: {generacion} | Fitness: {round(mejor_fit, 2)} | Coordenadas:,{coords_finales}")

    distancia = math.hypot(
        coords_finales[0] - goal_x,
        coords_finales[1] - goal_y
    ) #Calculamos la distancia entre el individuo y la meta

    if distancia <= tam_meta: #Si el individuo llego a la meta, terminamos
        print("\nSOLUCION ENCONTRADA")
        print("Generacion:", generacion)
        print("Fitness:", mejor_fit)
        print("Coordenadas finales:", coords_finales)
        print("Individuo:", mejor)
        break

#Mantenemos la ventana abierta hasta que el usuario la cierre
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()