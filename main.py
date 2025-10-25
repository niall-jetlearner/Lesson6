import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 500

score = 0
game_over = False

bee = Actor("Bee")
bee.pos = (100,100)

flower = Actor("Flower")
flower.pos = (200,200)

def draw():
    screen.blit("background", (0,0))
    flower.draw()
    bee.draw()
    screen.draw.text("Score: " + str(score), colour = "black", topleft = (10,10))

    if game_over:
        screen.fill("pink")
        screen.draw.text("Time's Up! Your Final Score is " + str(score), midtop = (WIDTH/2,10), fontsize=40, colour = "red")


def fplace():
    flower.x = randint(50, WIDTH - 50)
    flower.y = randint(50, HEIGHT - 50)


def time_up():
    global game_over
    game_over = True


def update():
    global score

    if keyboard.left:
        bee.x = bee.x - 2

    if keyboard.right:
        bee.x = bee.x + 2

    if keyboard.up:
        bee.y = bee.y - 2

    if keyboard.down:
        bee.y = bee.y + 2

    flower_collected = bee.colliderect(flower)

    if flower_collected:
        score = score + 10
        place_flower()

clock.schedule(time_up, 60.00)

pgzrun.go()

    