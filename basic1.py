import pygame

#ประกาศใช้งาน pygame
pygame.init()

#หัวข้อเกม
pygame.display.set_caption("เกมของฉัน")

#ขนาดหน้าจอเกม
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 300
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#แสดงหน้าจอเกม
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    pygame.display.flip()

pygame.quit()