import pygame
pygame.init()

# Fenster
RESOLUTION = (1024, 768)
pygame.display.set_mode(RESOLUTION)

# Game Loop
while True:

    # Event handler
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            exit()