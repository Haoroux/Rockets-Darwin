import pygame
import math

class Rockets ():

    color = (255,0,0)

    # Rocket shape
    r_s = [
        (0, -20),
        (-10, 20),
        (10, 20)]
    
    def __init__(self, pos=(0,0),velocity=(0,1)):
        self.__pos = pygame.Vector2(pos)
        self.__vel = pygame.Vector2(velocity)

    def draw_myself(self,window="screen"):
        points = []
        angle = self.__vel.as_polar()[1]
        angle = math.radians(angle+180)
        for x,y in self.r_s:
            new_x = x * math.cos(angle) + y * math.sin(angle)
            new_y = -x * math.sin(angle) + y * math.cos(angle)
            new_x += self.__pos.x
            new_y += self.__pos.y

            points.append((new_x,new_y))
        pygame.draw.polygon(window, self.color,points)

    def move(self,dt):
        self.__pos += self.__vel*dt