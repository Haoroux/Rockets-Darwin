import pygame
import rockets

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mon premier jeu")

running = True

r = rockets.Rockets()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    r.draw_myself(screen)
    r.move(1/10)
    pygame.display.flip()

pygame.quit()