import math
import pgzrun

WIDTH = 640
HEIGHT = 448

# Criação dos atores
player = Actor("player")
player.pos = WIDTH // 2, HEIGHT // 2

gun = Actor("gun")
offset = (30, -10)  # deslocamento relativo ao centro do player

# Variável para armazenar posição do mouse
mouse_x, mouse_y = player.pos

def draw():
    screen.clear()
    player.draw()
    gun.draw()

def update():
    # Movimento do player com teclado
    speed = 4
    if keyboard.left:
        player.x -= speed
    if keyboard.right:
        player.x += speed
    if keyboard.up:
        player.y -= speed
    if keyboard.down:
        player.y += speed

    # Atualiza posição da arma com base na posição do player
    gun.x = player.x + offset[0]
    gun.y = player.y + offset[1]

    # Calcula rotação da arma em direção ao mouse
    dx = mouse_x - gun.x
    dy = mouse_y - gun.y
    angle = math.degrees(math.atan2(-dy, dx))  # Inverte eixo Y para coordenadas da tela
    gun.angle = angle

def on_mouse_move(pos):
    global mouse_x, mouse_y
    mouse_x, mouse_y = pos
