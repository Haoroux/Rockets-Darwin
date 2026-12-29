import pygame

class finish_square:
    color = (255,255,0)

    r_s = [
        (-15,15),
        (-15,-15),
        (15,-15),
        (15,15)
    ]

    def __init__(self, pos):
        self.pos = pygame.Vector2(pos)
        self.radius = 10
        
    def draw_myself(self,window="screen"):
        points = []
        for x,y in self.r_s:
            new_x = x + self.pos.x
            new_y = y + self.pos.y

            points.append((new_x,new_y))

        pygame.draw.polygon(window, self.color, points)