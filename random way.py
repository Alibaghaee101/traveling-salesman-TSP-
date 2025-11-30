#(tsm) --> we wanna do this project with (random)


import numpy as np
from random import randint as rnd
from random import shuffle
import cv2
import matplotlib.pyplot as plt


# the main parameter
N_cities = 10
AREA_WIDTH = 1000
AREA_HIGHT = 1000





# we make a function for random city
def city_randomizer(n , w, h):
     city_list = []

     for i in range (n):
          x = rnd(20,w-20)
          y = rnd(20,h-20)

          city_list.append([x,y])

     return city_list
          
# we make a function for draw our city
def draw_city(img , location_list , color):
     for city in location_list:
          img = cv2.circle(img , city , 8 ,color, -1)
     return img
                          
# we make a function to create a random path
def random_path(location_list):
     shuffle(location_list)

     return location_list

# we make a function to draw the path 
def draw_path(img , path , color):
     for i in range (len(path)-1):
          img = cv2.line(img , path[i] , path[i+1] , color , 2 )
     return img

# we make a function to calculate the distance
def distance(path):
     dis = 0
     for i in range (len(path)-1):
          dis += np.sqrt((path[i][0] - path[i+1][0])**2 + (path[i][1] - path[i+1][1])**2)
     return dis









area = np.full((AREA_WIDTH , AREA_WIDTH , 3), 255 , np.uint8)
city_locations = city_randomizer(N_cities , AREA_HIGHT , AREA_WIDTH)

best_distance = None
# best_path = []  it is for what????

while True:
    area = np.full((AREA_WIDTH , AREA_WIDTH , 3), 255 , np.uint8)
    area = draw_city(area , city_locations , (11 , 152 , 200)) 
    path= random_path(city_locations)
    area = draw_path(area , path , (26 , 32 , 40))
    d = distance(path)
    if best_distance!= None:
         if d < best_distance:
              best_distance = d
              best_path = path.copy()
    else:
         best_distance = d
         best_path = path.copy()

    area = draw_path(area , best_path , (255 , 87 , 52))



    plt.imshow(area)
    plt.title(f'the best distance so far : {best_distance}')
    plt.grid()
    # plt.show()
    plt.pause(0.005)
    plt.clf()   


