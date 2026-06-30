import pygame
import math
import random

ancho = 500
alto = 400
pygame.init()
screen = pygame.display.set_mode((ancho, alto))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)
screen.fill((255, 255, 255))
running = True
ganaste = False

x = 0
y = 0
paso = 15
size = 10
Color_P = (0, 0, 255)

#---Meta
goal_x = 300
goal_y = 300
goal_radius = 10
Color_M = (255,0,0)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running == False
    
    if not ganaste:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            y -= paso
        if keys[pygame.K_DOWN]:
            y += paso
        if keys[pygame.K_LEFT]:
            x -= paso
        if keys[pygame.K_RIGHT]:
            x += paso
        x = max(0, min(ancho - size, x))
        y = max(0, min(alto - size, y))
    screen.fill((255,255,255))
    pygame.draw.circle(screen, Color_M, (goal_x, goal_y), goal_radius)
    pygame.draw.rect(screen, Color_P, (x, y, size, size))
    dist = math.hypot((x-goal_x), (y-goal_y))
    if dist < goal_radius:
        ganaste = True
    if ganaste:
        text = font.render("Ganaste!", True, (0,128,0))
        screen.blit(text,(ancho//2 - 100, alto//2 - 20))
    pygame.display.flip()
    clock.tick(30)

pygame.quit()