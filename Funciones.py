import pygame

class personaje():
    def __init__(self,screen, Color, x, y, Ancho , Alto,):
        self.forma =pygame.draw.rect(screen, Color, (x, y, Ancho, Alto))
        self.forma.center = (x, y)

