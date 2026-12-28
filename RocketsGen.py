import pygame
import rockets,obstacles

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mon premier jeu")

running = True

first_rocket = rockets.Rockets()
l_o = [obstacles.Obstacle((500,500))] #contains the obstacles
l_r = [first_rocket]

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:
            new_obstacle = obstacles.Obstacle(pygame.mouse.get_pos())
            l_o.append(new_obstacle)
    screen.fill((0, 0, 0))

    for i in l_o: #Show each obstacle
        if i is not None:
            i.draw_myself(screen)

    for r in l_r: #Updating each rocket, and see if they collide with an obstacle
        if r is not None:
            r.draw_myself(screen)
            r.move(1/11)
            for o in l_o:
                r.is_colliding(o.pos, o.radius)

    pygame.display.flip()

pygame.quit()