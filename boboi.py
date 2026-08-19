import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("Sleep Mode")
clock = pygame.time.Clock()

# Warna (RGB)
BG_COLOR = (30, 30, 46)
TEXT_COLOR = (205, 214, 244)
ZZZ_COLOR = (249, 226, 175)
SKIN_COLOR = (245, 224, 220)

font_main = pygame.font.SysFont("Arial", 22, bold=True)
font_zzz = pygame.font.SysFont("Arial", 18, bold=True)

zzz_y = 180
zzz_alpha = 255

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(BG_COLOR)

    # 1. Gambar Karakter (Kepala & Mata Merem)
    pygame.draw.circle(screen, SKIN_COLOR, (250, 220), 50)
    pygame.draw.arc(screen, (0, 0, 0), (220, 210, 20, 20), 3.14, 6.28, 3) # Mata Kiri
    pygame.draw.arc(screen, (0, 0, 0), (260, 210, 20, 20), 3.14, 6.28, 3) # Mata Kanan

    # 2. Teks Utama
    text_surface = font_main.render("orangnya sedang bobo", True, TEXT_COLOR)
    screen.blit(text_surface, (140, 310))

    # 3. Animasi "Zzz" Melayang
    zzz_surface = font_zzz.render("Z z z...", True, ZZZ_COLOR)
    screen.blit(zzz_surface, (310, zzz_y))
    
    # Logika Gerak Zzz
    zzz_y -= 1
    if zzz_y < 110:
        zzz_y = 180

    pygame.display.flip()
    clock.tick(60) # 60 FPS