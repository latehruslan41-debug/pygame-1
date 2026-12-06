import pygame

#ประกาศใช้งาน pygame
pygame.init()
pygame.display.set_caption("เกมของฉัน")

#ตั้งค่าสี (RGB) #ใส่สีที่ต้องการใช้ในเกม  #และเปลี่ยน -> #แสดงหน้าจอเกม
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

#ขนาดหน้าจอเกม
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 300
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

#แสดงหน้าจอเกม
screen.fill(WHITE)

#คั้งค่าข้อความและฟอนต์ 'ubuntusansmono'
# font = pygame.font.get_fonts()
# for font in font:
#     print(font)

#แสดงข้อความบนหน้าจอเกม
screen.fill(WHITE)  #ตั้งค่าพื้นหลังเป็นสีขาว

#ดึงฟอนต์
sys_font = pygame.font.SysFont('ubuntusansmono', 20)#ขนาดฟอนต์ 20
title_text = sys_font.render('Hello World', True, RED) #ข้อความที่ต้องการแสดงและสีของข้อความ


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.blit(title_text, (80, 100))
    pygame.display.update()
pygame.quit()