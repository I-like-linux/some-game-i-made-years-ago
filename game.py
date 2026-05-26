import pygame
import time
pygame.init()
h = 1000
l = 1000
GREEN = (0,100,0)
PLAYER_TAN = (210,180,140)
SKY_BLUE = (135, 206, 235)
screen = pygame.display.set_mode((l, h))
player = pygame.Rect(500, 100, 20, 20)
Ground = pygame.Rect(0, 980, 1000, 20)
GroundTrigger = pygame.Rect(0, 960, 1000, 20)
sky = pygame.Rect(0, 0, 1000, 1000)
Devmode = False
Game_Is_Running = True
NotOnGround = True
#///////////////////////////////////////////////////#
while Game_Is_Running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Game_Is_Running = False
    if player.colliderect(GroundTrigger):
        NotOnGround = False
    if player.colliderect(sky):
        PlrInBounds = True
    else:
        PlrInBounds = False
    screen.fill(SKY_BLUE)
    keys = pygame.key.get_pressed()
    #//////////KEY DETECTION//////////#
    if keys[pygame.K_UP] == True and not NotOnGround:
        player.move_ip(0, -60)
        time.sleep(0.01)
        NotOnGround = True
        time.sleep(0.05)
    if keys[pygame.K_LEFT] == True:
        player.move_ip(-20, 0)
        time.sleep(0.05)
    if keys[pygame.K_RIGHT] == True:
        player.move_ip(+20, 0)
        time.sleep(0.05)
    if keys[pygame.K_TAB] == True and Devmode == True:
        Devmode = False
    if keys[pygame.K_TAB] == True and Devmode == False:
        Devmode = True
    if keys[pygame.K_g] == True and Devmode:
       NotOnGround = False
    if PlrInBounds == False:
        player = pygame.Rect(500, 100, 20, 20)
        pygame.draw.rect(screen, (PLAYER_TAN), player)
        NotOnGround = True
    pygame.draw.rect(screen, (SKY_BLUE), sky)
    pygame.draw.rect(screen, (SKY_BLUE), GroundTrigger)
    pygame.draw.rect(screen, (GREEN), Ground)
    pygame.draw.rect(screen, (PLAYER_TAN), player)
    if NotOnGround == True:
        player.move_ip(+0, +20)
        time.sleep(0.07)
    #//////////UPDATE SCREEN//////////#
    pygame.display.update()
pygame.quit()
