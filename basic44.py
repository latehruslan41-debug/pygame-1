from pathlib import Path

import pygame

#ประกาศใช้งาน pygame
pygame.init()

# ชื่อเกมที่แสดงบนแถบด้านบนของหน้าต่าง
# สามารถเปลี่ยนชื่อได้ที่บรรทัดนี้ เช่น "เกมของฉัน"
GAME_TITLE = "เกมของฉัน"

#หัวข้อเกม
pygame.display.set_caption("เกมของฉัน")

#ตั้งค่าสี (RGB) #ใส่สีที่ต้องการใช้ในเกม  #และเปลี่ยน -> #แสดงหน้าจอเกม
# ใช้ชื่อเกมจากตัวแปรด้านบน ทำให้เปลี่ยนชื่อได้ง่าย
pygame.display.set_caption(GAME_TITLE)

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

# โหลดและเตรียมไอคอนสำหรับแสดงบนหน้าจอเกม
icon_path = Path(__file__).parent / 'angle_to.png'
icon_image = None

# แสดงโฟลเดอร์และชื่อรูป angle_to.png ใน terminal
print(f'โฟลเดอร์รูป: {icon_path.parent.resolve()}')
print(f'ชื่อรูป: {icon_path.name}')
print(f'ที่อยู่รูปเต็ม: {icon_path.resolve()}')

if icon_path.exists():
    icon_image = pygame.image.load(icon_path).convert_alpha()
    icon_image = pygame.transform.scale(icon_image, (64, 64))
else:
    print(f'ไม่พบไฟล์ไอคอน: {icon_path}')

#ดึงฟอนต์จากเครื่องคอมพิวเตอร์ 
# font = pygame.font.get_fonts()
# for font in font:
#     print(font)

#ดึงชื่อ icon ในเครื่องคอมพิวเตอร์แสดงบน terminal



ICON_EXTENSIONS = {'.ico', '.png', '.jpg', '.jpeg', '.svg'}


def print_icons(folder):
    """Print icon files found recursively under folder."""
    icon_files = sorted(
        path for path in Path(folder).rglob('*')
        if path.is_file() and path.suffix.lower() in ICON_EXTENSIONS
    )

    print(f'พบไอคอน {len(icon_files)} ไฟล์ใน {Path(folder).resolve()}')
    for number, icon_file in enumerate(icon_files, start=1):
        # แสดงชื่อโฟลเดอร์ ชื่อไฟล์รูป และที่อยู่เต็มใน terminal
        print(f'\nรูปที่ {number}')
        print(f'โฟลเดอร์: {icon_file.parent.resolve()}')
        print(f'ชื่อรูป: {icon_file.name}')
        print(f'ที่อยู่เต็ม: {icon_file.resolve()}')


print_icons(Path(__file__).parent)

ICON_EXTENSIONS = {'.ico', '.png', '.jpg', '.jpeg', '.svg'}


def print_icons(folder):
    """Print icon files found recursively under folder."""
    icon_files = sorted(
        path for path in Path(folder).rglob('*')
        if path.is_file() and path.suffix.lower() in ICON_EXTENSIONS
    )

    print(f'พบไอคอน {len(icon_files)} ไฟล์ใน {Path(folder).resolve()}')
    for number, icon_file in enumerate(icon_files, start=1):
        print(f'{number}. {icon_file.resolve()}')


print_icons(Path(__file__).parent)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(massage_text, (200, 100))
    if icon_image is not None:
        screen.blit(icon_image, (260, 180))
    pygame.display.update()

    # screen.fill((0, 0, 0))
    # pygame.display.flip()

pygame.quit()
