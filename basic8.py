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
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x = event.pos[0]
            mouse_y = event.pos[1]
            paddle_rect.centerx = mouse_x
            paddle_rect.centery = mouse_y

    screen.fill(WHITE)
    screen.blit(paddle, paddle_rect)
    pygame.display.flip()

pygame.quit()
