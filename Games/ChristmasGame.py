#import
import pgzrun
from random import randint

# W, H, T
WIDTH = 800
HEIGHT = 480
TITLE = "SANTA'S PRESENT CATCHER!"

# Actors/Position
santa = Actor("santa")
santa.pos = (100, 380)

gift = Actor("gift")
gift.pos = (randint(300,750), 0)

snowball = Actor("snowball")
snowball.pos = (randint(300,750), 0)

# Variables
score = 0
message = ""

# Drawing
def draw():
    screen.blit("christmasbg", (0,0))

    santa.draw()
    gift.draw()
    snowball.draw()

    screen.draw.text(f"Gifts: {score}", color="WHITE", fontsize=35, pos=(20,20))

    if message == "YAY!!!":
        screen.draw.text("YAY!!!", color="RED", fontsize=75, pos=(100,50))

    if message == "OH NO!!!":
        screen.draw.text("OH NO!!!", color="RED", fontsize=75, pos=(100,50))

# Updating
def update():
    global score, message

    # Santa movement
    if keyboard.right:
        santa.x += 7

    if keyboard.left:
        santa.x -= 7

    # Keep Santa on screen
    if santa.x < 50:
        santa.x = 50

    if santa.x > 750:
        santa.x = 750

    # Falling objects
    gift.y += 4
    snowball.y += 6

    # Reset gift
    if gift.y > HEIGHT:
        gift.pos = (randint(300,750), 0)

    # Reset snowball
    if snowball.y > HEIGHT:
        snowball.pos = (randint(300,750), 0)

    # Collect gifts
    if santa.colliderect(gift) and gift.y >= santa.y:
        score += 1
        message = "YAY!!!"
        gift.pos = (randint(300,750), 0)

    # Touch snowball
    if santa.colliderect(snowball) and snowball.y >= santa.y:
        message = "OH NO!!!"
        snowball.pos = (randint(300,750), 0)

pgzrun.go()