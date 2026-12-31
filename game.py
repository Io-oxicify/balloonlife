import pgzrun
import random

TITLE = "Balloon Life"
WIDTH = 800
HEIGHT = 600

ball = Actor("ball", (400, 300))

velocity = 0
gravity = 0.1
jump_str = -8
game_over = False
jumps = 0
x_velo = 0
losesfx = lambda: sounds.gameover.play()

music.play("theme.wav")

def draw():
    screen.fill("skyblue")
    screen.draw.filled_rect(Rect((0, 550), (800, 50)), "darkgreen")
    ball.draw()
    screen.draw.text(f"score: {jumps}", center=(60, 10), fontsize=40, color="black")
    if game_over:
        screen.draw.text("you lose, restart the program to reset ;)", center=(400, 250), fontsize=60, color="red")

def update():
    global velocity, game_over, x_velo

    ball.x += x_velo

    if game_over:
        music.stop()
        return

    velocity += gravity
    ball.y += velocity

    if ball.left <= 0:
        ball.left = 0
        x_velo *= -1

    if ball.right >= WIDTH:
        ball.right = WIDTH
        x_velo *= -1

    if ball.bottom >= 550:
        ball.bottom = 550
        game_over = True
        losesfx()

    if ball.top <= -30:
        ball.top = -30
        game_over = True
        losesfx()

def on_key_down(key):
    global velocity, gravity, jump_str, jumps, x_velo

    if not game_over:
        velocity = jump_str
        gravity += 0.01
        jump_str -= 0.01
        jumps += 1
        x_velo = random.randint(-4, 4)
        sounds.boing.play()

def on_mouse_down():
    global velocity, gravity, jump_str, jumps, x_velo

    if not game_over:
        velocity = jump_str
        gravity += 0.01
        jump_str -= 0.01
        jumps += 1
        x_velo = random.randint(-4, 4)
        sounds.boing.play()
pgzrun.go()
