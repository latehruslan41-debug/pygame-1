import pygame


pygame.init()

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 300
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Centered image")

WHITE = (255, 255, 255)
paddle = pygame.image.load("Image/paddle.png").convert_alpha()
paddle = pygame.transform.scale(paddle, (120, 30))

# วางจุดกึ่งกลางของรูปไว้ที่จุดกึ่งกลางของหน้าจอ
paddle_rect = paddle.get_rect(center=screen.get_rect().center)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # แสดงชื่อปุ่มทุกครั้งที่มีการกดปุ่มบนคีย์บอร์ด
        # if event.type == pygame.KEYDOWN:
        #     print(f"กดปุ่ม: {pygame.key.name(event.key)}")
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            print("Up Arrow")
        if keys[pygame.K_DOWN]:
            print("Down Arrow")
        if keys[pygame.K_LEFT]:
            print("Left Arrow")
        if keys[pygame.K_RIGHT]:
            print("Right Arrow")
    screen.fill(WHITE)
    screen.blit(paddle, paddle_rect)
    pygame.display.update()

pygame.quit()
