#import
import pgzrun
from random import randint

# W, H, T
WIDTH = 740
HEIGHT = 480
TITLE = "SPACE INVADER"

#Actors/Position
ship = Actor("barco")
ship.pos = (50,240)

enemy1 = Actor("enemy")
enemy1.pos = (690,randint(50,430))

bullet = Actor("bullet")


#Variables
fired = False
bullets = []

#DEFINING
#drawing
def draw():
    screen.blit("galaxy", (0,0))
    ship.draw()
    enemy1.draw()
    for bullet in bullets:
        bullet.draw()
#updating
def update():
    global fired, bullet
    if keyboard.up:
        ship.y -=10
        if ship.y <= 60:
            ship.y = 60
    if keyboard.down:
        ship.y +=10
        if ship.y >= 420:
            ship.y = 420
    enemy1.x -= 3
    if enemy1.x <= 0:
        enemy1.pos = (690,randint(50,430))
    if keyboard.space:
        bullet.pos = (ship.x + 50, ship.y)
        bullets.append(bullet)
    for bullet in bullets:
        bullet.x += 3
        
pgzrun.go()