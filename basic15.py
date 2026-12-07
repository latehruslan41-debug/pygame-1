import pygame
import random
pygame.init()
pygame.display.set_caption("my-game")
#ตั้งค่าสี (RGB)
WHITE = (255,255,255)
BLACK = (0,0,0)
RED   = (255,0,0)
BLUE  = (0,0,255)
GREEN = (0,255,0)

#ความเร็ว speed
SPEED = 15
#FPS
FPS = 180
clock=pygame.time.Clock()
#ขนาดหน้าจอ
SCREEN_W = 600
SCREEN_H = 300
screen = pygame.display.set_mode((SCREEN_W,SCREEN_H))
#โหลดภาพ paddle
paddle=pygame.image.load("Image/paddle.png")
paddle=pygame.transform.scale(paddle,(120,30))#ขนาด paddle
paddle_rect = paddle.get_rect()
paddle_rect.centerx = SCREEN_W // 2 #กำหนอจุดเริ่มของ paddle
paddle_rect.centery = SCREEN_H // 2 #กำหนอจุดเริ่มของ paddle
#โหลดภาพ ball
ball = pygame.image.load("Image/ball.png")
ball = pygame.transform.scale(ball,(50,50)) #ขนาด ball
ball_rect = ball.get_rect()
ball_rect.center=(SCREEN_W // 2,SCREEN_H // 2-100) #กำหนอจุดเริ่มของ ball

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #การชน
        if paddle_rect.colliderect(ball_rect):
            ball_rect.left=random.randint(0,SCREEN_W-32)
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and paddle_rect.top>0: #กำหนดวัตถุไม่ให้ทะลุจอบน
            paddle_rect.y-=SPEED
        if keys[pygame.K_DOWN] and paddle_rect.bottom<SCREEN_H: #กำหนดวัตถุไม่ให้ทะลุจอล่าง
            paddle_rect.y+=SPEED
        if keys[pygame.K_LEFT] and paddle_rect.left>0: #กำหนดวัตถุไม่ให้ทะลุจอซ้าย
            paddle_rect.x-=SPEED
        if keys[pygame.K_RIGHT] and paddle_rect.right<SCREEN_W: #กำหนดวัตถุไม่ให้ทะลุจอขวา
            paddle_rect.x+=SPEED
    #แสดงภาพ
    screen.fill(WHITE)
    screen.blit(paddle, paddle_rect)
    screen.blit(ball,ball_rect)
    #แสดงขอบเขตวัตถุหรือครอบ
    #pygame.draw.rect(screen,GREEN,paddle_rect,2)
    #pygame.draw.rect(screen,GREEN,ball_rect,2)
    pygame.display.update()
    clock.tick(FPS)


pygame.quit()
