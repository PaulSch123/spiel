import pygame
pygame.init()

#Auflösung festlegen
WIDTH = 1024
HEIGHT = 768
RESOLUTION = (WIDTH, HEIGHT)
screen = pygame.display.set_mode(RESOLUTION)

#Player
w, h = 50, 50
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

#Gameloop
while True:

#eventhandler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    screen.fill((255, 255, 255))
    pygame.draw.rect(screen, (0, 255, 128), player)
    pygame.display.flip()

