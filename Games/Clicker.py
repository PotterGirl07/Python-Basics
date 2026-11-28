import pgzrun, random

WIDTH = 500
HEIGHT = 500

fish = Actor("fish.png")
fish.pos = (75,75)
score = 0
game = None

def draw():
    screen.blit("ocean",(0,0))
    fish.draw()
    screen.draw.text(f"Score ~ {score}",color = "black", fontsize = 30, pos = (350,30))
    if game:
        screen.draw.text("Yay!",color = "black", fontsize = 30, pos = (200,30))
    else:
        screen.draw.text("Oops!",color = "black", fontsize = 30, pos = (200,30))

def on_mouse_down(pos):
    global score, game
    if fish.collidepoint(pos):
        x = random.randint(50,450)
        y = random.randint(50,450)
        fish.pos = (x,y)
        score += 1
        game = True
    else:
        game = False

pgzrun.go()