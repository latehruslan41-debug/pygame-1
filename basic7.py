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

#แสดงขนาดบน terminal
screen_rect = screen.get_rect()
print(screen_rect.width)
print(screen_rect.height)
print(screen_rect.centerx)
print(screen_rect.centery)
print(screen_rect.center)
print(screen_rect.size)

#โหลดรูปภาพ
paddle = pygame.image.load("Image/paddle.png")
paddle = pygame.transform.scale(paddle,(120,30))#ปรับขนาดภาพ

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #แสดงภาพ
        screen.blit(paddle,(100,100))#แสดงภาพขนาด
        pygame.display.update()

pygame.quit()