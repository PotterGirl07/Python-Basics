
import pgzrun
from random import randint

WIDTH = 800
HEIGHT = 480
TITLE = "CATCH THE APPLES!!"

girl = Actor("girl")
girl.pos = (WIDTH/2, 400)

apple = Actor("apple")
apple.pos = (randint(50,750), randint(0,50))

worm = Actor("worm")
worm.pos = (randint(50,750), 0)

count = 0
ouch = False

def draw():
    screen.blit("farm", (0,0))
    girl.draw()
    apple.draw()
    worm.draw()

    if count%5 == 0:
         screen.draw.text("BRAVO!!!", (WIDTH/2, 30), color="YELLOW")

    if girl.colliderect(worm):
        screen.draw.text("OUCH!!!", (WIDTH/2, 30), color="RED")

def update():
    global count, ouch

    apple.y += 4
    worm.y += 3

    if apple.y >= HEIGHT:
        apple.y = 100
        apple.x = randint(50,750)

    if worm.y >= HEIGHT:
        worm.y = 0
        worm.x = randint(50,750)

    if keyboard.left:
        girl.x -= 7

    if keyboard.right:
        girl.x += 7

    if girl.colliderect(apple) and apple.y > girl.y - 20:
         count += 1
         apple.pos = (randint(50,750), randint(0,50))

    if girl.colliderect(worm):
         ouch = True
         worm.pos = (randint(50,750), 0)

pgzrun.go()
