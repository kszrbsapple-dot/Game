import pygame

pygame.init()

# Fenster
RESOLUTION = (1024, 768)  # Breite, Hoehe in Pixel
fenster = pygame.display.set_mode(RESOLUTION)

# Player 
player = pygame.Rect(0, 0, 100, 100)

# Game Loop
while True:

    # 1. Ereignisse: Wurde das Fenster geshlossen?
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    
    #Rendern
    fenster.fill((255, 255, 255))
    pygame.draw.rect(fenster, (0, 255, 205), player)
    pygame.display.flip()