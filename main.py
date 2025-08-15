import pgzrun
import sys
from player import Player
from enemy import Enemy



TITLE = "Rougue"
FPS = 60
WIDTH = 960
HEIGHT = 480

#UI
playButton = Rect((432, 138), (99, 56)) #432, 138 - 99 56
leaveButton = Rect((430, 222), (108, 63)) #430 222 -- 108 63
music.play("assovio_fiufiu")
music.set_volume(0.2)
musicOn = True
soundOn = True
musicIcon = Actor("music_on", (425+9, 305+12))
soundIcon = Actor("sound_on", (510+7,305+10))
HeartContainer3 = Actor("heart", (50, 15))
HeartContainer2 = Actor("heart", (50 + 60, 15))
HeartContainer1 = Actor("heart", (50 + 60*2, 15))

player = Player((WIDTH // 2, HEIGHT // 2))
enemies = [Enemy((WIDTH // 3, HEIGHT // 3)), Enemy((100, 100)), Enemy((900, 100)), Enemy((900, 400))]
attacks = []
gameState = "ui"



def draw():
    global player
    if gameState == "ui":
        screen.clear()
        screen.blit("menu", (0,0))
        musicIcon.draw()
        soundIcon.draw()
        #screen.draw.rect(playButton, "black")
        #screen.draw.rect(leaveButton, "black")
    elif gameState == "playing":
        screen.clear()
        screen.blit("background", (0,0))
        if player.health >= 3:    
            HeartContainer1.draw()
        if player.health >= 2:
            HeartContainer2.draw()
        if player.health >= 1:
            HeartContainer3.draw()        
        player.draw()
        for enemy in enemies:
            enemy.draw()
        for attack in attacks:
            attack.draw()
    elif gameState == "gameOver":
        screen.clear()
        screen.blit("gameover",(0,0))
    elif gameState == "win":
        screen.clear()
        screen.blit("win",(0,0))
def update():
    global enemies, attacks, player, gameState
    if gameState == "playing":
        player.move(keyboard)   
        player.update()
        enemies = [enemy for enemy in enemies if enemy.alive]
        for enemy in enemies:
            damage = enemy.move(player)
            if damage:
                if soundOn:
                    sounds.roblox_death.play()
                damage = False
            enemy.update()
        attacks = [attack for attack in attacks if attack.duration > 0 ]
        for attack in attacks:
            attack.duration -=1
        if not player.alive:
            gameState ="gameOver"
            print("player morto, game over")
            #enemies.clear()
            attacks.clear()
            player = None
        if not enemies:
            gameState = "win"
            print("todos os inimigos derrotados")
            enemies.clear()
            attacks.clear()
        
def on_key_down(key):
    if key== keys.Z:
        newAtack = player.attack(enemies)
        if newAtack:
            if soundOn:
                sounds.roblox_sword.play()
            attacks.append(newAtack)

def on_mouse_down(pos):
    global gameState, soundOn, musicOn

    if gameState == "ui" and playButton.collidepoint(pos):
        gameState = "playing"
    elif gameState == "ui" and leaveButton.collidepoint(pos):
        sys.exit()

    elif gameState == "ui" and musicIcon.collidepoint(pos):
        if musicOn:
            music.pause()
            musicOn = False
            musicIcon.image = "music_off" 
        else:
            music.unpause()
            musicOn = True
            musicIcon.image = "music_on" 
    elif gameState == "ui" and soundIcon.collidepoint(pos):
        if soundOn:
            soundOn = False
            soundIcon.image = "sound_off"
        else:
            soundOn = True
            soundIcon.image = "sound_on"  
        
pgzrun.go()