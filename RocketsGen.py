import pygame
import random
import Rocket,Obstacle,Finish_square

#####################################Setting part
pygame.init()

width = 960
height = 720

screen = pygame.display.set_mode((width, height))
font = pygame.font.Font(None, 36)
pygame.display.set_caption("miam")

running = True

goal = Finish_square.finish_square((width/2,30))
l_o = [] #contains the obstacles
population_data = {} #experience population’s names,genes and data
clock = pygame.time.Clock()

simulation_frame = 60
acceleration_range = 10
simulation_time = 3
item_per_generation = 50

for i in range(item_per_generation):
    r_data={} #Setting the data of the new rocket
    r_acc_l = [] #rocket accelerations list

    for a in range(simulation_frame*simulation_time):
        new_a = (random.uniform(-acceleration_range,acceleration_range),random.uniform(-acceleration_range,acceleration_range))
        r_acc_l.append(new_a)

    r_data["object"] = Rocket.Rocket(pos=(width/2,height))
    r_data["acceleration"] = r_acc_l #contains all the acceleration that the rocket will do.
    r_data["alive"] = True

    population_data[f"rocket_{i}"] = r_data #adding it in the population data

##################################### Functions
def mutation(l): #returns a list
    for i in range(len(l)):
        if random.random()<0.05:
            l[i] = (random.uniform(-acceleration_range,acceleration_range),random.uniform(-acceleration_range,acceleration_range))
    return l

def crossover(l_a,l_b): 
    l_size = len(l_a)
    cut_index = random.randint(0,l_size)
    new_l = []
    for i in range(l_size):
        if i>cut_index:
            new_l.append(l_b[i])
        else:
            new_l.append(l_a[i])
    return new_l


def selection(data):
    a = {"name":None,"dist_obj_goal":None} #First better
    b = {"name":None,"dist_obj_goal":None} #Second better

    for name in data:
        r = data[name]["object"]
        dist_r_goal = r.pos.distance_to(goal.pos)

        if a["name"] is None or a["dist_obj_goal"]>dist_r_goal:
            #The first becomes second
            b["name"] = a["name"]
            b["dist_obj_goal"] = a["dist_obj_goal"]

            a["name"] = name
            a["dist_obj_goal"] = dist_r_goal

        elif b["name"] is None or b["dist_obj_goal"]>dist_r_goal:
            b["name"] = name
            b["dist_obj_goal"] = dist_r_goal

    return a,b

def new_generation():
    #Picks the two bests parents
    best_rocket,second_best_rocket = selection(population_data)

    #Mix genes
    for name in population_data:
        if name != best_rocket["name"] and name != second_best_rocket["name"]:
            mixed_genes = crossover(population_data[best_rocket["name"]]["acceleration"],population_data[second_best_rocket["name"]]["acceleration"])
            new_genes = mutation(mixed_genes)

            population_data[name]["object"] = Rocket.Rocket(pos=(width/2,height))
            population_data[name]["acceleration"] = new_genes
        else:
            population_data[name]["object"] = Rocket.Rocket(pos=(width/2,height),color=(0,255,255))



        population_data[name]["alive"] = True


    

##################################### Game loop
tick = 0 #What time in the game
generation = 0 #What generation are we in. 

while running:
    dt = clock.tick(simulation_frame)/1000
    if tick >= simulation_time*simulation_frame:
        generation += 1
        new_generation()
        tick = 0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button ==1:
            new_obstacle = Obstacle.Obstacle(pygame.mouse.get_pos())
            l_o.append(new_obstacle)
    screen.fill((0, 0, 0))

    for i in l_o: #Show each obstacle
        if i is not None:
            i.draw_myself(screen)

    for name in population_data: #Updating each rocket, and see if they collide with an obstacle
        r = population_data[name]["object"]
        if population_data[name]["alive"]:
            r.apply_force(population_data[name]["acceleration"][tick])
            r.move(dt)
            r.draw_myself(screen)
        if l_o is not None:
            for o in l_o:
                if r.is_colliding(o.pos, o.radius):
                    population_data[name]["alive"] = False


    goal.draw_myself(screen)
    hud = font.render(f"Generation: {generation}  Tick: {tick}", True, (255, 255, 255))
    screen.blit(hud, (10, 10))
    tick += 1
    pygame.display.flip()

pygame.quit()