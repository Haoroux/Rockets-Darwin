import pygame
import math

class Rockets:

    color = (255,0,0)#RED

    # Rocket shape
    r_s = [
        (-15, 15),
        (-15, -15),
        (15, 0)]
    
    def __init__(self, pos=(0,0),velocity=(1,1)):
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(velocity)
        self.radius = 10

    def draw_myself(self,window="screen"): #Applying velocity rotation, and new position
        points = []
        angle = self.vel.as_polar()[1]
        angle = math.radians(angle)
        for x,y in self.r_s:
            new_x = x * math.cos(-angle) + y * math.sin(-angle)
            new_y = -x * math.sin(-angle) + y * math.cos(-angle)
            new_x += self.pos.x
            new_y += self.pos.y

            points.append((new_x,new_y))
        pygame.draw.polygon(window, self.color,points)

    def move(self,dt): #updating rocket position
        self.pos += self.vel*dt

    def is_colliding(self,other_pos, other_radius):
        dist = self.pos.distance_squared_to(other_pos)
        total_radius = (self.radius+other_radius)**2
        if dist<= total_radius:
            print("collision")
            return True
        return False