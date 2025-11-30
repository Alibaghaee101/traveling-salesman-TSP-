## tsm problem with GA

'''
1- initial population ---> we shuld make the first initial population(random)
2- repopulation 
    1- cross over ---> we only copy the parent 
    2- mutation ----> we use swap mutation
3- fitness  -----> validation
4- sort -----> the best distance
5- elimminate 
6- loop
'''

#import the library
from random import randint as rnd
from random import shuffle
import numpy as np
import cv2
import matplotlib.pyplot as plt

#setting parameter
N_CITIES = 4
WIDTH = 500
HIGHT = 500
POPULATION_SIZE = 200
EPOCH = 200

#city randomizer function  = output ----> [[386, 270], [440, 350], [176, 356], [392, 95]]
def random_city_generator(n, w, h): 
    offset = 20
    cities = []
    i = 0

    while i < n:
        city_locations = [rnd(offset , w-offset) , rnd(offset , h-offset)]
        if city_locations not in cities:
            cities.append(city_locations)
            i+=1
    return cities




#initial population function = output ----> [[0, 1, 2, 3, None], [3, 2, 0, 1, None], [3, 0, 2, 1, None], [1, 0, 2, 3, None]]
def init_population(n, ps):
    population_list = []

    for i in range(ps):
        path = [i for i in range(n)]
        shuffle(path)
        path += [None]
        population_list.append(path)
    return population_list



#cross over function = output ----> [[0, 1, 3, 2, None], [2, 3, 0, 1, None], [2, 3, 1, 0, None], [3, 1, 0, 2, None], [0, 1, 3, 2, None], [2, 3, 0, 1, None], [2, 3, 1, 0, None], [3, 1, 0, 2, None]]
def cross_over(population_list, n, p):
    for i in range(p):
        path = population_list[i][:n] + [None]
        population_list.append(path)
    return population_list



#mutation function = output ---->[[0, 2, 1, 3, None], [1, 3, 2, 0, None], [0, 2, 1, 3, None], [3, 2, 0, 1, None], [0, 1, 2, 3, None], [1, 3, 0, 2, None], [0, 2, 3, 1, None], [1, 2, 0, 3, None]]
def mutation(population_list, n, p):
    length = p*2

    i=p
    while i < length:
        cell_1 = rnd(0 , n-1)
        cell_2 = rnd(0, n-1)

        if cell_1 != cell_2:
            population_list[i][cell_1] , population_list[i][cell_2] = population_list[i][cell_2] , population_list[i][cell_1]

            i+=1
    return population_list






#fittnes function = output -------> 
# [1, 2, 3, 0, np.float64(604.3452629221931)]
# [2, 0, 1, 3, np.float64(787.1169572859809)]
# [1, 3, 0, 2, np.float64(618.6142481905686)]
# [2, 3, 0, 1, np.float64(608.1395228758372)]
# [1, 2, 0, 3, np.float64(585.4317885090924)]
# [2, 0, 3, 1, np.float64(618.6142481905687)]
# [0, 3, 1, 2, np.float64(462.5043127970929)]
# [2, 3, 1, 0, np.float64(806.0304316990816)]
def path_cordinate(cities_location , path):
    cordinate = []

    for i in path:
        cordinate.append(cities_location[i])
    return cordinate

def euclidean_distance(path):
    distance = 0
    for i in range(len(path)-1):
        distance += np.sqrt((path[i][0] - path[i+1][0])**2 + (path[i][1] - path[i+1][1])**2)
    return distance


def fittnes(population_list, n , location_list):
    for i in range(len(population_list)):
        if population_list[i][-1] == None:
            current_path = path_cordinate(location_list, population_list[i][:n]+[population_list[i][0]])
            d = euclidean_distance(current_path)
            population_list[i][n] = d
       
    return population_list




#sort function  = output -------> 
# [1, 3, 0, 2, np.float64(506.61787368191733)]
# [1, 0, 3, 2, np.float64(528.4313483989583)]
# [3, 2, 0, 1, np.float64(643.660663118096)] 
# [0, 2, 3, 1, np.float64(655.4395294438264)]
# [2, 0, 1, 3, np.float64(675.6925336046937)]
# [1, 2, 3, 0, np.float64(706.9174972989455)]
# [2, 1, 0, 3, np.float64(727.1705014598127)]
# [2, 1, 3, 0, np.float64(738.9493677855431)]

def sort(population_list , k):
    population_list.sort(key = lambda x : x[k])

    return population_list



# we make a function for draw our city
def draw_city(img , location_list , color):
     for city in location_list:
          img = cv2.circle(img , city , 8 ,color, -1)
     return img


# we make a function to draw the path 
def draw_path(img , path , color):
     for i in range (len(path)-1):
          img = cv2.line(img , path[i] , path[i+1] , color , 2 )
     return img



#main
if __name__ == "__main__": 
    cities_locations = random_city_generator(N_CITIES, WIDTH, HIGHT)
    # print(cities_locations)
    current_population = init_population(N_CITIES , POPULATION_SIZE)
    # print(current_population)

    for i in range( 0 , EPOCH):
        current_population = cross_over(current_population, N_CITIES, POPULATION_SIZE)
        # print(current_population)
        current_population = mutation(current_population, N_CITIES, POPULATION_SIZE)
        # print(current_population)
        current_population = fittnes(current_population, N_CITIES, cities_locations)
        current_population = sort(current_population, N_CITIES)
        current_population = current_population[:POPULATION_SIZE]
    else:
        print("the best solution and distance: " , current_population[0])
        area = np.full((WIDTH , HIGHT , 3), 255 , np.int16)
        area = draw_city(area, cities_locations , (40, 42, 54))
        current_path = path_cordinate(cities_locations, current_population[0][:N_CITIES])
        current_path += [current_path[0]]
        print(current_path)
        area = draw_path(area, current_path, (34, 164, 241))

        plt.imshow(area)
        plt.grid()
        plt.show()

    