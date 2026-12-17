import pygame
pygame.init()

#Auflösung festlegen
RESOLUTION = (1024, 768)
screen = pygame.display.set_mode(RESOLUTION)

#Player
player = pygame.Rect(0, 0, 100, 100)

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

