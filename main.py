import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)  # Breite, Hoehe in Pixel
fenster = pygame.display.set_mode(RESOLUTION)

# Game Loop
while True:

    # 1. Ereignisse: Wurde das Fenster geshlossen?
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    #Rendern
    fenster.fill((255, 255, 255))
    pygame.display.flip()