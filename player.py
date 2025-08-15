import pgzrun
from pgzero.actor import Actor

class Player(Actor):
    def __init__(self, pos):
        super().__init__("rougue_idle_0", pos)
        self.speed = 5
        self.health = 3
        self.damage = 1
        self.RANGE = 50
        self.attackDuration = 0
        self.attacking = False
        self.alive = True
        self.imunity = False
        self.imunityDuration = 0
        self.IMUNITYDURATION = 60
        self.cooldown = False
        self.cooldownTimer = 0
        self.COOLDOWN = 30
        # sprite sheet
        self.runFrames = ["rougue_run_0", "rougue_run_1", "rougue_run_2", "rougue_run_3", "rougue_run_4", "rougue_run_5"]
        self.idleFrames = ["rougue_idle_0", "rougue_idle_1", "rougue_idle_2", "rougue_idle_3" ]
        self.frame = 0
        self.animationTimer = 0
        self.animationSpeed = 10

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
    
    def takeDamage(self):
        if not self.imunity:
            self.health -= 1
            print(f"Dano causado ao Player vida restante {self.health}")
            #sounds.roblox_death.play()
            self. imunity =True
            self.imunityDuration = self.IMUNITYDURATION
            if self.health <= 0:
                self.alive = False


    def move(self, keyboard):
        if not self.attacking:
            moving = False
            if keyboard.left:
                self.x -= self.speed
                moving = True
            if keyboard.right:
                self.x += self.speed
                moving = True
            if keyboard.up:
                self.y -= self.speed    
                moving = True
            if keyboard.down:
                self.y += self.speed
                moving = True
            if moving:
                self.runAnimation()
            else:
                self.idleAnimation()

    def update(self):
        if self.cooldown:
            self.cooldownTimer -= 1
            if self.cooldownTimer <= 0:
                self.cooldown = False
        if self.attacking:
            self.attackDuration -= 1
            if self.attackDuration <= 0:
                self.attacking = False
        if self.imunity:
            self.imunityDuration -= 1
            if self.imunityDuration <= 0:
                self.imunity = False
    def attack(self, enemies):
        if not self.cooldown:   
            slashPos = (self.pos[0] + self.RANGE,  self.pos[1])
            slash = Actor("slash_0", slashPos)
            #sounds.roblox_sword.play()
            self.attacking = True
            self.attackDuration = 10
            slash.duration = 10
            self.cooldown = True
            self.cooldownTimer = self.COOLDOWN
            for enemy in enemies:
                if slash.colliderect(enemy):
                    enemy.takeDamage(self.damage)
            return slash
        else:
            return False
pgzrun.go()

        
            