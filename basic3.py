import pygame

#ประกาศใช้งาน pygame
pygame.init()

#หัวข้อเกม
pygame.display.set_caption("เกมของฉัน")

#ตั้งค่าสี (RGB) #ใส่สีที่ต้องการใช้ในเกม  #และเปลี่ยน -> #แสดงหน้าจอเกม
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

#ขนาดหน้าจอเกม
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 300
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#แสดงหน้าจอเกม
screen.fill(WHITE)

#ออกแบบรูปทรงต่าง ๆ บนหน้าจอเกม
pygame.draw.line(screen, RED, (0, 0), (100,100), 5)  #เส้นทแยงมุม
pygame.draw.rect(screen, GREEN, (100, 100, 100, 100))  #สี่เหลี่ยม
pygame.draw.circle(screen, BLUE, (200, 200), 50)  #วงกลม

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        pygame.display.update()

    # screen.fill((0, 0, 0))
    # pygame.display.flip()

pygame.quit()