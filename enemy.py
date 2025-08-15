import pgzrun
import math
from pgzero.actor import Actor

class Enemy(Actor):
    def __init__(self, pos):
        super().__init__("knight_idle_0", pos)
        self.speed = 1
        self.health = 3
        self.damage = 1
        self.range = 30
        self.attackDuration = 0
        self.attacking = False
        self.alive = True
        # sprite sheet
        self.runFrames = ["knight_run_0", "knight_run_1", "knight_run_2", "knight_run_3", "knight_run_4", "knight_run_5"]
        self.idleFrames = ["knight_idle_0", "knight_idle_1", "knight_idle_2", "knight_idle_3" ]
        self.frame = 0
        self.animationTimer = 0
        self.animationSpeed = 10

    def takeDamage(self, damage):
        self.attacking = True
        self.attackDuration = 10
        self.health -= damage
        print(f"Dano causado {damage} vida restante {self.health}")
        if self.health <= 0:
            self.alive = False

    def runAnimation(self):
        self.animationTimer +=1
        if self.animationTimer >= self.animationSpeed:
            self.animationTimer = 0
            self.frame += 1
            self.frame %= len(self.runFrames)
            self.image = self.runFrames[self.frame]
    def idleAnimation(self):
        self.animationTimer +=1
        if self.animationTimer >= self.animationSpeed:
            self.animationTimer = 0
            self.frame += 1
            self.frame %= len(self.idleFrames)
            self.image = self.idleFrames[self.frame]

    def update(self):
        if self.attacking:
            self.attackDuration -= 1
            if self.attackDuration <= 0:
                self.attacking = False
        if self.health <= 0:
            self.alive = False
    
    def move(self, player):
        moving = False 
        if not self.attacking:
            dx = player.x - self.x
            dy = player.y - self.y  
            distance = math.sqrt(dx**2 + dy**2)
            if distance > 1:
                self.x += (dx / distance)* self.speed
                self.y += (dy / distance)* self.speed
                moving = True
        if moving:
            self.runAnimation()
        else:
            self.idleAnimation()
        if self.colliderect(player) and not player.imunity:
            player.takeDamage()
            return True
        else:
            return False