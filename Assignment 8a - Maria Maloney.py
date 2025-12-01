import pygame, sys
from pygame.locals import*
pygame.init()

screenW= 900
screenH = 500
screen = pygame.display.set_mode((screenW, screenH))
pygame.display.set_caption('myGame')

colorBlack = (0,0,0)
colorRed = (255,0,0)
frogBGC= (255,227,232)

pX = 100
pY = 100
pW= 0.4
pH=pW

loadImage = pygame.image.load("frogHoppingSprite.png")
loadImage.set_colorkey(frogBGC)


imageW = 3888
numberOfImages = 9
step = imageW/numberOfImages
imageH = 432
imageX = 0
imageY = 0
counter = 0

running = True
while running == True:
    screen.fill(colorBlack)
    key = pygame.key.get_pressed()

    if key[pygame.K_LEFT]:
        pX-=1
    if key[pygame.K_RIGHT]:
        pX+=1
    if key[pygame.K_UP]:
        pY-=1
    if key[pygame.K_DOWN]:
        pY+=1

    if pX<0:
        pX=0
    if pY<0:
        pY=0
    if pX>screenW-pW:
        pX=screenW-pW
    if pY>screenH-pH:
        pY=screenH-pH


    pRect = pygame.Rect((pX,pY,pW,pH))

    screen.blit(loadImage, (pX,pY),(imageX,imageY,432,432))
    counter+=8

    pygame.display.set_caption(f"{counter}")

    if counter % step==0:
        imageX=counter
    if counter>=imageW-step:
        counter=0

    pygame.display.update()

    for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            if key[pygame.K_ESCAPE]:
                running = False
pygame.quit()
sys.exit()
    
