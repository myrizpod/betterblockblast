import copy

from Cube import Cube
from Grid import Grid
from Object import Object

import random




ALL_OBJECTS =[ Object([Cube(0,0,0),Cube(0,0,1)]),
               Object([Cube(0,0,0),Cube(0,0,1),Cube(0,0,-1)]),
               Object([Cube(0,0,0),Cube(0,0,1),Cube(0,0,-1),Cube(0,0,2)]),
               Object([Cube(0,0,0),Cube(0,0,1),Cube(0,0,-1),Cube(0,0,2),Cube(0,0,-2)]),
               Object([Cube(0,0,0),Cube(0,1,-1),Cube(0,-1,1)]),
               Object([Cube(0,0,0),Cube(0,0,1),Cube(0,0,-1),Cube(0,1,-1)]),
               Object([Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0),Cube(0,0,0)]),
               Object([Cube(0,1,1),Cube(0,1,0),Cube(0,1,-1),Cube(0,0,-1),Cube(0,-1,-1)]),
               Object([Cube(0,0,0),Cube(0,0,-1),Cube(0,-1,0)]),
               Object([Cube(0,0,0),Cube(0,1,0),Cube(0,0,1),Cube(0,0,-1)]),
               Object([Cube(0,0,0),Cube(0,0,1),Cube(0,1,1),Cube(0,1,0),Cube(0,1,-1),Cube(0,0,-1)]),
               Object([Cube(0,0,0),Cube(0,0,-1),Cube(0,1,0),Cube(0,1,1)]),
               Object([Cube(0,0,0),Cube(0,1,0),Cube(0,0,1),Cube(0,1,1)]),
               Object([Cube(0,0,0)])

]




def give_random_objects(grid):
    objects = []
    for i in range(3):
        obj = copy.deepcopy(ALL_OBJECTS[random.randint(0,len(ALL_OBJECTS)-1)])
        for _ in range(random.randint(0,3)):
            obj.rotate()
        if  random.randint(0,1) == 1:
            obj.mirrorX()
        obj.setColor(random.randint(0,9))    
        objects.append(obj)
    return objects

def give_objects(grid,depth=3):
    if depth==0:
        return []
    obj = copy.deepcopy(ALL_OBJECTS[random.randint(0,len(ALL_OBJECTS)-1)])
    for _ in range(random.randint(0,3)):
        obj.rotate()
    if  random.randint(0,1) == 1:
        obj.mirrorX()
    obj.setColor(random.randint(0,9))
    spots = all_valid_spot(obj,grid)
    if spots == []:
        return give_objects(grid,depth)
    newGrid = copy.deepcopy(grid)
    newGrid.place_object(obj,spots[random.randint(0,len(spots)-1)])
    objects = give_objects(newGrid,depth-1)
    objects.append(obj)
    return objects

def auto_place(grid,depth=3):
    if depth==0:
        return []
    obj = copy.deepcopy(ALL_OBJECTS[random.randint(0,len(ALL_OBJECTS)-1)])
    for _ in range(random.randint(0,3)):
        obj.rotate()
    if  random.randint(0,1) == 1:
        obj.mirrorX()
    obj.setColor(random.randint(0,9))
    spots = all_valid_spot(obj,grid)
    if spots == []:
        return give_objects(grid,depth)
    newGrid = grid
    newGrid.place_object(obj,spots[random.randint(0,len(spots)-1)])
    objects = give_objects(newGrid,depth-1)
    objects.append(obj)
    return []

def all_valid_spot(object,grid):
    all_spot = []
    for i in range(grid.size):
        for j in range(grid.size):
            if grid.can_place(object,(i,j)):
                all_spot.append((i,j))
    return all_spot

