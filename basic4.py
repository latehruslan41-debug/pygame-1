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

#คั้งค่าข้อความและฟอนต์ 'ubuntusansmono' #เมื่อต้องการตั้งค่าลบ->#ดึงฟอนต์จากเครื่องคอมพิวเตอร์ หรือ # จากใน code
sys_font = pygame.font.SysFont('ubuntusansmono', 36)
massage_text = sys_font.render('Hello, Pygame!', True, RED)

#ดึงฟอนต์จากเครื่องคอมพิวเตอร์ 
# font = pygame.font.get_fonts()
# for font in font:
#     print(font)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        screen.blit(massage_text, (200, 100))
        pygame.display.update()

    # screen.fill((0, 0, 0))
    # pygame.display.flip()

pygame.quit()