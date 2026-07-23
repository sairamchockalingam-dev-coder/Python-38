import math
import pygame
import random

pygame.init()
pygame.mixer.init()
width,height=800,600
screen=pygame.display.set_mode((width,height))
clock=pygame.time.Clock()
score=0

background=pygame.Surface((width,height))
for y in range(height):
    t=y/height
    r=20+int(t*80)
    g=40+int(t*120)
    b=70+int(t*140)
    pygame.draw.line(background,(r,g,b),(0,y),(width,y))
for i in range(30):
    center=(random.randint(0,width),random.randint(0,height))
    radius=random.randint(20,80)
    pygame.draw.circle(background,(120,180,220),center,radius,2)

class Entity(pygame.sprite.Sprite):
    def __init__(self,color,x,y):
        super().__init__()
        self.image=pygame.Surface((40,40))
        self.image.fill(color)
        self.rect=self.image.get_rect(center=(x,y))

class Player(Entity):
    def update(self):
        keys=pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.rect.x-=5
        if keys[pygame.K_RIGHT]:
            self.rect.x+=5
        if keys[pygame.K_UP]:
            self.rect.y-=5
        if keys[pygame.K_DOWN]:
            self.rect.y+=5
        self.rect.clamp_ip(screen.get_rect())

class Enemy(Entity):
    pass

player=Player((0,255,0),width//2,height//2)
enemies=pygame.sprite.Group()
for _ in range(7):
    x=random.randint(20,width-20)
    y=random.randint(20,height-20)
    enemies.add(Enemy((255,0,0),x,y))
all_sprites=pygame.sprite.Group(player,enemies)

def make_sound(frequency,duration,volume=0.4):
    sample_rate=44100
    length=int(sample_rate*duration)
    buffer=bytearray()
    for i in range(length):
        value=int(volume*32767*math.sin(2*math.pi*frequency*i/sample_rate))
        buffer += value.to_bytes(2,'little',signed=True)
    return pygame.mixer.Sound(buffer=bytes(buffer))

hit_sound=make_sound(440,0.12)
start_sound=make_sound(220,0.25)
start_sound.play()

running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    player.update()
    hits=pygame.sprite.spritecollide(player,enemies,False)
    if hits:
        score+=len(hits)
        hit_sound.play()
        for enemy in hits:
            enemy.rect.center=(random.randint(20,width-20),random.randint(20,height-20))
    screen.blit(background,(0,0))
    all_sprites.draw(screen)
    font=pygame.font.Font(None,36)
    screen.blit(font.render(f"Score: {score}",True,(255,255,255)),(10,10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
