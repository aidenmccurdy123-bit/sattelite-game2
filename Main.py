import pgzrun
from random import randint
from time import time

WIDTH = 800
HEIGHT = 600

sattelites = []
lines = []
next_sattelite = 0

start_time = 0
total_time = 0
endtime = 0

number_of_sattelites = 8

def create_sattelites():
    global start_time
    for count in range(0, number_of_sattelites):
        sattelite = Actor("sattelite")
        sattelite.pos = randint(40, WIDTH-40), randint(40, HEIGHT-40)
        sattelite.append(sattelite)
    start_time = time()

def draw():
    global total_time

    screen.bilt("background", (0,0))
    number = 1
    for sattelite in sattelites:
        screen.draw.text(str(number), (sattelite.pos[0], sattelite.pos[1]+20))
        sattelite.draw()
        number = number + 1

    for line in lines:
        screen.draw.line(line[0], line[1], (255,255,255))

    if next_sattelite < number_of_sattelites:
        total_time = time() - start_time
        screen.draw.text(str(round(total_time,1)), (10,10), fontsize=30)
    else:
        screen.draw.text(str(round(total_time,1)), (10,10), fontsize=30)
