import pygame
import numpy as np
import Funciones 
import Adjetivos
#creamos la ventana
pygame.init()
screen = pygame.display.set_mode((Adjetivos.Ancho_Ventana, Adjetivos.Alto_Ventana))
#colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
Green = (0, 255, 0)
Red = (255, 0, 0)
Blue = (0, 0, 255)

#logica del programa

mover_derecha = False
mover_izquierda = False
mover_arriba = False
mover_abajo = False
x = 0
y = 0
velocidadx = 3
velocidady = 3
clock = pygame.time.Clock()


#bucle principal
running = True
while running:
    #Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #movimientos de teclado
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                mover_izquierda = True
                print("izquierda")
            elif event.key == pygame.K_d:
                mover_derecha = True
                print("derecha")
            elif event.key == pygame.K_w:
                mover_arriba = True
                print("arriba")
            elif event.key == pygame.K_s:
                mover_abajo = True
                print("abajo")

        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                mover_izquierda = False
            elif event.key == pygame.K_d:
                mover_derecha = False
            elif event.key == pygame.K_w:
                mover_arriba = False
            elif event.key == pygame.K_s:
                mover_abajo = False
    #Logica
    
    
    
    if mover_derecha:
        x += velocidadx
    elif mover_izquierda:
        x -= velocidadx
    elif mover_arriba:
        y -= velocidady
    elif mover_abajo:
        y += velocidady
    
    
    
    #Fondo de pantalla
    screen.fill(WHITE)
    #Zona de dibujo
    jugador = pygame.draw.circle(screen, Green, (x, y), 20)
    Enemigo = pygame.draw.rect(screen, Blue, (200, 200, 100, 100))
    
    pygame.draw.line(screen, Red, (100, 200), (700, 300), 7)

    if jugador.colliderect(Enemigo):
        print("Colision")
        
    #Actualizar pantalla
    pygame.display.flip()
    clock.tick(60)