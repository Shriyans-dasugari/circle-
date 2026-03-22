import pygame
pygame.init()
screen = pygame.display.set_mode((600,600))




while True:
    for i in pygame.event.get():
        if i.type==pygame.QUIT:
            exit()
    