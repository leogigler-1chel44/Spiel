import pygame
pygame.init()

# fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)
fenster=  pygame.display.set_mode(RESOLUTION)

# Player
w, h = 100, 100
player = pygame.Rect((WIDTH-w)//2, (HEIGHT-h)//2, w, h)

# Game loop
while True:

    # Event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    # Rendern
    fenster.fill("grey")
    pygame.draw.rect(fenster, (0, 255, 200), player)
    pygame.display.flip()