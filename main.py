import pygame
pygame.init()

# fenster
RESOLUTION = (1024, 768)
fenster=  pygame.display.set_mode(RESOLUTION)

# Player
pygame.Rect(0, 0, 100, 100)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    fenster.fill("lightgreen")
    pygame.display.flip()